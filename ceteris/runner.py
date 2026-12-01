"""Orquestrador deterministico sobre tools/ e descoberta/validacao de skills."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import re
import shutil
import sys
import urllib.error

from ceteris.state import load_state, validate_state
from tools.check_ai_cliches import ClicheMatch, load_dictionary, scan_text
from tools.check_bib import CitationRef, extract_citations_from_text, parse_bib
from tools.query_openalex import WorkRecord, search_works, to_bibtex

PACKAGE_REPO_ROOT = Path(__file__).resolve().parents[1]

HUMAN_TAG_RE = re.compile(r"\[REESCRITA HUMANA[^\]]*\]", re.IGNORECASE)
TBD_TOKEN_RE = re.compile(r"(?<!\w)TBD(?!\w)")
COMMENT_RE = re.compile(r"(?<!\\)%.*")

REQUIRED_SKILL_SECTIONS = (
    "## Objetivo",
    "## Entradas Obrigatórias",
    "## Procedimento",
    "## Regras e Restrições",
    "## Formato de Saída",
    "## Critério de Conclusão",
)
VALID_SKILL_PHASES = {"1", "2", "3", "4", "5", "6", "7", "domain", "gate"}

REQUIRED_PROJECT_DIRS = (
    "artifacts",
    "data/raw",
    "code/scripts",
    "code/outputs",
    "paper/sections",
    "paper/tables",
    "paper/figures",
    "paper/submission",
)


@dataclass(frozen=True)
class SkillInfo:
    slug: str
    code: str
    description: str
    phase: str
    subagent: str
    path: Path

    @property
    def is_domain(self) -> bool:
        return self.phase == "domain"


@dataclass(frozen=True)
class MarkerIssue:
    file: str
    line: int
    kind: str
    snippet: str


@dataclass(frozen=True)
class IntegrityReport:
    passed: bool
    tex_count: int
    orphan_citations: list[CitationRef]
    missing_id_citations: list[CitationRef]
    marker_issues: list[MarkerIssue]
    cliche_matches: list[ClicheMatch]


def resolve_skills_dir(root: Path) -> Path:
    local = root / ".agent" / "skills"
    if local.is_dir():
        return local
    fallback = PACKAGE_REPO_ROOT / ".agent" / "skills"
    return fallback


def discover_skills(skills_dir: Path) -> tuple[list[SkillInfo], list[str]]:
    if not skills_dir.is_dir():
        return [], [f"Diretório de skills não encontrado: {skills_dir}"]

    skills: list[SkillInfo] = []
    errors: list[str] = []

    for entry in sorted(skills_dir.iterdir()):
        if not entry.is_dir():
            continue
        skill_md = entry / "SKILL.md"
        if not skill_md.is_file():
            errors.append(f"{entry.name}: arquivo SKILL.md ausente.")
            continue

        content = skill_md.read_text(encoding="utf-8")
        fm_match = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", content, flags=re.DOTALL)
        if not fm_match:
            errors.append(f"{entry.name}: frontmatter YAML inválido ou ausente.")
            continue

        meta: dict[str, str] = {}
        for line in fm_match.group(1).splitlines():
            if not line.strip():
                continue
            if ":" not in line:
                errors.append(f"{entry.name}: linha inválida no frontmatter: '{line}'.")
                continue
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip().strip('"').strip("'")

        name = meta.get("name", "")
        desc = meta.get("description", "")
        phase = meta.get("phase", "")
        subagent = meta.get("subagent", "")

        if name != entry.name:
            errors.append(f"{entry.name}: campo 'name' ('{name}') difere do diretório.")
        if not desc:
            errors.append(f"{entry.name}: campo 'description' vazio.")
        if phase not in VALID_SKILL_PHASES:
            errors.append(f"{entry.name}: campo 'phase' inválido ('{phase}').")
        if not subagent:
            errors.append(f"{entry.name}: campo 'subagent' vazio.")

        for section in REQUIRED_SKILL_SECTIONS:
            if section not in content:
                errors.append(f"{entry.name}: seção obrigatória ausente ('{section}').")

        body_after_fm = content[fm_match.end() :].strip()
        if len(body_after_fm) < 250:
            errors.append(f"{entry.name}: conteúdo excessivamente curto/genérico (<250 caracteres).")

        prefix = entry.name.split("-", 1)[0].upper()
        skills.append(
            SkillInfo(
                slug=entry.name,
                code=prefix,
                description=desc,
                phase=phase,
                subagent=subagent,
                path=skill_md,
            )
        )

    return skills, errors


def ensure_project_tree(root: Path) -> list[str]:
    created: list[str] = []
    for rel in REQUIRED_PROJECT_DIRS:
        target = root / rel
        if not target.is_dir():
            target.mkdir(parents=True, exist_ok=True)
            created.append(rel)
    return created


def _collect_project_tex(root: Path) -> list[Path]:
    tex_files: list[Path] = []
    sec_dir = root / "paper" / "sections"
    if sec_dir.is_dir():
        tex_files.extend(sorted(sec_dir.glob("*.tex")))
    main_tex = root / "paper" / "main.tex"
    if main_tex.is_file():
        tex_files.append(main_tex)
    return tex_files


def scan_pending_markers(text: str, source_name: str) -> list[MarkerIssue]:
    issues: list[MarkerIssue] = []
    for line_no, raw_line in enumerate(text.splitlines(), start=1):
        tag_match = HUMAN_TAG_RE.search(raw_line)
        if tag_match:
            issues.append(
                MarkerIssue(
                    file=source_name,
                    line=line_no,
                    kind="REESCRITA_HUMANA",
                    snippet=raw_line.strip()[:120],
                )
            )
        clean_line = COMMENT_RE.sub("", raw_line)
        if TBD_TOKEN_RE.search(clean_line):
            issues.append(
                MarkerIssue(
                    file=source_name,
                    line=line_no,
                    kind="TBD",
                    snippet=clean_line.strip()[:120],
                )
            )
    return issues


def run_integrity_check(root: Path, cliche_config: Path | None = None) -> IntegrityReport:
    tex_files = _collect_project_tex(root)
    bib_path = root / "paper" / "refs.bib"
    bib_entries = parse_bib(bib_path.read_text(encoding="utf-8")) if bib_path.is_file() else {}
    cliche_dict = load_dictionary(cliche_config, merge_defaults=True)

    orphans: list[CitationRef] = []
    missing_id: list[CitationRef] = []
    markers: list[MarkerIssue] = []
    cliches: list[ClicheMatch] = []

    for tex_path in tex_files:
        rel_name = tex_path.relative_to(root).as_posix()
        text = tex_path.read_text(encoding="utf-8")

        for ref in extract_citations_from_text(text, rel_name):
            entry = bib_entries.get(ref.key)
            if entry is None:
                orphans.append(ref)
            elif not entry.has_identifier:
                missing_id.append(ref)

        markers.extend(scan_pending_markers(text, rel_name))
        cliches.extend(scan_text(text, rel_name, cliche_dict))

    passed = not (orphans or missing_id or markers or cliches)
    return IntegrityReport(
        passed=passed,
        tex_count=len(tex_files),
        orphan_citations=orphans,
        missing_id_citations=missing_id,
        marker_issues=markers,
        cliche_matches=cliches,
    )


def format_integrity_report(report: IntegrityReport) -> str:
    bib_ok = not report.orphan_citations and not report.missing_id_citations
    markers_ok = not report.marker_issues
    cliches_ok = not report.cliche_matches

    lines = [
        f"Ceteris Integrity Gate (IN) — Scanned {report.tex_count} .tex file(s)",
        "-" * 64,
        f"[{'PASS' if bib_ok else 'VETO'}] 1. Bibliography (refs.bib + DOI/URL)",
    ]
    for ref in report.orphan_citations:
        lines.append(f"       - {ref.file}:{ref.line}: orphan citation '\\cite{{{ref.key}}}' missing from paper/refs.bib")
    for ref in report.missing_id_citations:
        lines.append(f"       - {ref.file}:{ref.line}: cited key '{ref.key}' lacks 'doi' or 'url' in paper/refs.bib")

    lines.append(f"[{'PASS' if markers_ok else 'VETO'}] 2. Pending Markers ([REESCRITA HUMANA] / TBD)")
    for issue in report.marker_issues:
        lines.append(f"       - {issue.file}:{issue.line}: [{issue.kind}] {issue.snippet}")

    lines.append(f"[{'PASS' if cliches_ok else 'VETO'}] 3. AI Lexical Clichés (PT-BR / EN-US)")
    for m in report.cliche_matches:
        lines.append(f"       - {m.file}:{m.line}: [{m.language}] \"{m.phrase}\" -> {m.snippet}")

    total_issues = (
        len(report.orphan_citations)
        + len(report.missing_id_citations)
        + len(report.marker_issues)
        + len(report.cliche_matches)
    )
    lines.append("-" * 64)
    if report.passed:
        lines.append("VERDICT: PASS (0 violations)")
    else:
        lines.append(f"VERDICT: VETO ({total_issues} violation(s) blocking phase transition)")
    return "\n".join(lines) + "\n"


def append_bibtex_entry(bib_path: Path, work: WorkRecord) -> tuple[bool, str]:
    existing_text = bib_path.read_text(encoding="utf-8") if bib_path.is_file() else ""
    entries = parse_bib(existing_text)
    if work.doi:
        for entry in entries.values():
            if entry.fields.get("doi", "").lower() == work.doi.lower():
                return False, entry.key

    entry_str = to_bibtex(work)
    key_match = re.match(r"^@[A-Za-z]+\{([^,]+),", entry_str)
    cite_key = key_match.group(1) if key_match else "entry"
    suffix = ord("a")
    base_key = cite_key
    while cite_key in entries:
        cite_key = f"{base_key}{chr(suffix)}"
        suffix += 1
        entry_str = to_bibtex(work, key=cite_key)

    bib_path.parent.mkdir(parents=True, exist_ok=True)
    prefix = "" if not existing_text or existing_text.endswith("\n\n") else ("\n" if existing_text.endswith("\n") else "\n\n")
    bib_path.write_text(existing_text + prefix + entry_str + "\n", encoding="utf-8")
    return True, cite_key


def run_doctor(root: Path, skip_network: bool = False) -> tuple[bool, str]:
    checks: list[tuple[str, str, str]] = []
    ok = True

    py_ver = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
    if sys.version_info >= (3, 10):
        checks.append(("OK", "Python >= 3.10", py_ver))
    else:
        checks.append(("FAIL", "Python >= 3.10", py_ver))
        ok = False

    git_bin = shutil.which("git")
    if git_bin:
        checks.append(("OK", "Git CLI", git_bin))
    else:
        checks.append(("FAIL", "Git CLI", "git not found in PATH"))
        ok = False

    latex_bin = shutil.which("latexmk") or shutil.which("pdflatex")
    if latex_bin:
        checks.append(("OK", "LaTeX Compiler", latex_bin))
    else:
        checks.append(("WARN", "LaTeX Compiler", "pdflatex/latexmk not found (optional for CLI checks)"))

    skills_dir = resolve_skills_dir(root)
    skills, skill_errors = discover_skills(skills_dir)
    if skills and not skill_errors:
        domain_codes = sorted(s.code for s in skills if s.is_domain)
        checks.append(("OK", "Skills YAML Contract", f"{len(skills)} skills valid (domains: {', '.join(domain_codes)})"))
    else:
        detail = "; ".join(skill_errors[:3]) if skill_errors else "0 skills found"
        checks.append(("FAIL", "Skills YAML Contract", detail))
        ok = False

    state_file = root / "STATE.md"
    if state_file.is_file():
        try:
            st = load_state(state_file)
            valid_doms = {s.code for s in skills if s.is_domain} if skills else None
            st_errs = validate_state(st, valid_doms)
            if st_errs:
                checks.append(("FAIL", "STATE.md Schema", "; ".join(st_errs)))
                ok = False
            else:
                checks.append(("OK", "STATE.md Schema", f"phase={st.current_phase}, id={st.paper_id}"))
        except (ValueError, OSError) as exc:
            checks.append(("FAIL", "STATE.md Schema", str(exc)))
            ok = False
    else:
        checks.append(("WARN", "STATE.md Schema", f"not found in {root} (run 'ceteris init')"))

    if skip_network:
        checks.append(("SKIP", "OpenAlex / Crossref API", "skipped via --skip-network"))
    else:
        try:
            res = search_works("econometrics", limit=1, timeout=6.0)
            if res:
                checks.append(("OK", "OpenAlex / Crossref API", "reachable"))
            else:
                checks.append(("WARN", "OpenAlex / Crossref API", "reachable but returned 0 results"))
        except (urllib.error.URLError, TimeoutError, ValueError) as exc:
            checks.append(("WARN", "OpenAlex / Crossref API", f"offline/unreachable ({exc})"))

    lines = ["Ceteris Environment Doctor", "-" * 64]
    for status, label, detail in checks:
        lines.append(f"[{status:<4}] {label:<25} {detail}")
    lines.append("-" * 64)
    lines.append("DOCTOR RESULT: HEALTHY" if ok else "DOCTOR RESULT: ISSUES FOUND")
    return ok, "\n".join(lines) + "\n"
