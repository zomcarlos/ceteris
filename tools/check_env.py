#!/usr/bin/env python3
"""Standalone environment, Agent Skills contract, and STATE.md checker (stdlib only)."""

from __future__ import annotations

import argparse
from dataclasses import dataclass, field
from pathlib import Path
import re
import shutil
import sys
import urllib.error

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from tools.query_openalex import search_works

VALID_LANGUAGES = {"en-US", "pt-BR"}
VALID_STAGE_STATUSES = {"PENDING", "IN_PROGRESS", "APPROVED"}
VALID_INTEGRITY_STATUSES = {"PENDING", "PASS", "VETO"}
REQUIRED_STAGES = (
    "stage_1_design",
    "stage_2_literature",
    "stage_3_analysis",
    "stage_4_writing",
    "stage_5_submission",
)
REQUIRED_INTEGRITY_KEYS = ("empirical_check", "manuscript_check")

REQUIRED_SKILL_SECTIONS = (
    "## Objective",
    "## Required Inputs",
    "## Procedure",
    "## Rules and Constraints",
    "## Output Format",
    "## Completion Criteria",
)
BASELINE_SKILLS = {
    "ceteris-start",
    "ceteris-recap",
    "ceteris-search",
    "ceteris-check",
    "ceteris-design",
    "ceteris-literature",
    "ceteris-analysis",
    "ceteris-write",
    "ceteris-review",
    "domain-economic-theory",
    "domain-econometrics",
    "domain-development",
    "domain-industrial-org",
}
VALID_SKILL_KINDS = {"utility", "stage", "domain"}


@dataclass(frozen=True)
class SkillInfo:
    slug: str
    kind: str
    description: str
    stage: str
    code: str
    path: Path

    @property
    def is_domain(self) -> bool:
        return self.kind == "domain"


@dataclass
class PaperState:
    paper_id: str = "example-2026-01"
    title: str = "TBD"
    language: str = "en-US"
    target_journal: str = "TBD"
    jel_codes: list[str] = field(default_factory=list)
    active_domains: list[str] = field(default_factory=list)
    current_stage: int = 1
    stages: dict[str, str] = field(default_factory=lambda: {k: "PENDING" for k in REQUIRED_STAGES})
    integrity: dict[str, str] = field(default_factory=lambda: {k: "PENDING" for k in REQUIRED_INTEGRITY_KEYS})


def _strip_yaml_comment(raw: str) -> str:
    in_quote: str | None = None
    for idx, ch in enumerate(raw):
        if ch in ('"', "'"):
            if in_quote is None:
                in_quote = ch
            elif in_quote == ch:
                in_quote = None
        elif ch == "#" and in_quote is None:
            return raw[:idx].rstrip()
    return raw.strip()


def _parse_scalar(val: str) -> str:
    cleaned = _strip_yaml_comment(val).strip()
    if len(cleaned) >= 2 and cleaned[0] == cleaned[-1] and cleaned[0] in ('"', "'"):
        return cleaned[1:-1]
    return cleaned


def _parse_inline_list(val: str) -> list[str]:
    cleaned = _strip_yaml_comment(val).strip()
    if not (cleaned.startswith("[") and cleaned.endswith("]")):
        return [_parse_scalar(cleaned)] if cleaned else []
    inner = cleaned[1:-1].strip()
    if not inner:
        return []
    return [_parse_scalar(item) for item in inner.split(",") if _parse_scalar(item)]


def load_state(state_path: Path) -> PaperState:
    if not state_path.is_file():
        raise FileNotFoundError(f"STATE.md not found at {state_path}")
    content = state_path.read_text(encoding="utf-8")
    match = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n?", content, flags=re.DOTALL)
    if not match:
        raise ValueError(f"Missing or invalid YAML frontmatter in {state_path}")

    state = PaperState()
    section: str | None = None

    for raw_line in match.group(1).splitlines():
        if not _strip_yaml_comment(raw_line):
            continue
        indent = len(raw_line) - len(raw_line.lstrip(" "))
        line = _strip_yaml_comment(raw_line).strip()
        if ":" not in line:
            continue
        key, raw_val = line.split(":", 1)
        key = key.strip()
        raw_val = raw_val.strip()

        if indent == 0:
            if key in ("stages", "integrity"):
                section = key
                continue
            section = None
            if key == "paper_id":
                state.paper_id = _parse_scalar(raw_val)
            elif key == "title":
                state.title = _parse_scalar(raw_val)
            elif key == "language":
                state.language = _parse_scalar(raw_val)
            elif key == "target_journal":
                state.target_journal = _parse_scalar(raw_val)
            elif key == "jel_codes":
                state.jel_codes = _parse_inline_list(raw_val)
            elif key == "active_domains":
                state.active_domains = [d.upper() for d in _parse_inline_list(raw_val)]
            elif key == "current_stage":
                state.current_stage = int(_parse_scalar(raw_val))
        elif section == "stages":
            state.stages[key] = _parse_scalar(raw_val).upper()
        elif section == "integrity":
            state.integrity[key] = _parse_scalar(raw_val).upper()

    return state


def validate_state(state: PaperState, valid_domains: set[str] | None = None) -> list[str]:
    errors: list[str] = []
    if state.language not in VALID_LANGUAGES:
        errors.append(f"Invalid language '{state.language}' (allowed: {sorted(VALID_LANGUAGES)}).")
    if len(state.active_domains) > 2:
        errors.append(f"At most 2 active domains allowed (found: {state.active_domains}).")
    if valid_domains is not None:
        unknown = [d for d in state.active_domains if d not in valid_domains]
        if unknown:
            errors.append(f"Unknown domain(s): {unknown} (installed: {sorted(valid_domains)}).")
    if not (1 <= state.current_stage <= 5):
        errors.append(f"current_stage out of range 1..5: {state.current_stage}.")
    for stage_key in REQUIRED_STAGES:
        actual = state.stages.get(stage_key)
        if actual not in VALID_STAGE_STATUSES:
            errors.append(f"Stage '{stage_key}' has invalid status '{actual}' (allowed: {sorted(VALID_STAGE_STATUSES)}).")
    for int_key in REQUIRED_INTEGRITY_KEYS:
        actual = state.integrity.get(int_key)
        if actual not in VALID_INTEGRITY_STATUSES:
            errors.append(
                f"Integrity gate '{int_key}' has invalid status '{actual}' (allowed: {sorted(VALID_INTEGRITY_STATUSES)})."
            )
    return errors


def discover_skills(skills_dir: Path) -> tuple[list[SkillInfo], list[str]]:
    if not skills_dir.is_dir():
        return [], [f"Skills directory not found: {skills_dir}"]

    skills: list[SkillInfo] = []
    errors: list[str] = []
    found_slugs: set[str] = set()
    domain_codes: dict[str, str] = {}

    for entry in sorted(skills_dir.iterdir()):
        if not entry.is_dir():
            continue
        found_slugs.add(entry.name)
        skill_md = entry / "SKILL.md"
        if not skill_md.is_file():
            errors.append(f"{entry.name}: missing SKILL.md.")
            continue

        content = skill_md.read_text(encoding="utf-8")
        fm_match = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", content, flags=re.DOTALL)
        if not fm_match:
            errors.append(f"{entry.name}: missing or invalid YAML frontmatter.")
            continue

        meta: dict[str, str] = {}
        for line in fm_match.group(1).splitlines():
            if not line.strip():
                continue
            if ":" not in line:
                errors.append(f"{entry.name}: invalid frontmatter line: '{line}'.")
                continue
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip().strip('"').strip("'")

        name = meta.get("name", "")
        desc = meta.get("description", "")
        kind = meta.get("kind", "")
        stage = meta.get("stage", "")
        code = meta.get("code", "").upper()

        if name != entry.name:
            errors.append(f"{entry.name}: frontmatter 'name' ('{name}') does not match directory.")
        if not desc:
            errors.append(f"{entry.name}: empty 'description' field.")
        if kind not in VALID_SKILL_KINDS:
            errors.append(f"{entry.name}: invalid 'kind' ('{kind}', expected one of {sorted(VALID_SKILL_KINDS)}).")
        if kind == "stage" and stage not in {"1", "2", "3", "4", "5"}:
            errors.append(f"{entry.name}: stage skill must declare 'stage' in 1..5 (got '{stage}').")
        if kind == "domain":
            if not re.fullmatch(r"[A-Z]{2}", code):
                errors.append(f"{entry.name}: domain skill must declare a 2-letter uppercase 'code' (got '{code}').")
            elif code in domain_codes:
                errors.append(f"{entry.name}: duplicate domain code '{code}' (already used by {domain_codes[code]}).")
            else:
                domain_codes[code] = entry.name

        for section in REQUIRED_SKILL_SECTIONS:
            if section not in content:
                errors.append(f"{entry.name}: missing required section ('{section}').")

        body_after_fm = content[fm_match.end() :].strip()
        if len(body_after_fm) < 250:
            errors.append(f"{entry.name}: skill body too short/generic (<250 chars).")

        skills.append(SkillInfo(slug=entry.name, kind=kind, description=desc, stage=stage, code=code, path=skill_md))

    missing = sorted(BASELINE_SKILLS - found_slugs)
    if missing:
        errors.append(f"Missing baseline skill(s): {', '.join(missing)}.")

    return skills, errors


def run_env_check(root: Path, skip_network: bool = False) -> tuple[bool, str]:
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
        checks.append(("WARN", "LaTeX Compiler", "pdflatex/latexmk not found (optional until Stage 4)"))

    skills_dir = root / ".agents" / "skills"
    skills, skill_errors = discover_skills(skills_dir)
    if skills and not skill_errors:
        domain_codes = sorted(s.code for s in skills if s.is_domain)
        checks.append(("OK", "Agent Skills Contract", f"{len(skills)} skills valid (domains: {', '.join(domain_codes)})"))
    else:
        detail = "; ".join(skill_errors[:3]) if skill_errors else "0 skills found"
        checks.append(("FAIL", "Agent Skills Contract", detail))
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
                checks.append(("OK", "STATE.md Schema", f"stage={st.current_stage}/5, id={st.paper_id}"))
        except (ValueError, OSError) as exc:
            checks.append(("FAIL", "STATE.md Schema", str(exc)))
            ok = False
    else:
        checks.append(("WARN", "STATE.md Schema", f"not found in {root} (invoke ceteris-start)"))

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

    lines = ["Ceteris Environment Check", "-" * 64]
    for status, label, detail in checks:
        lines.append(f"[{status:<4}] {label:<25} {detail}")
    lines.append("-" * 64)
    lines.append("DOCTOR RESULT: HEALTHY" if ok else "DOCTOR RESULT: ISSUES FOUND")
    return ok, "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate Ceteris environment, Agent Skills, and STATE.md.")
    parser.add_argument("--root", type=Path, default=Path("."), help="Project root directory.")
    parser.add_argument("--skip-network", action="store_true", help="Skip live OpenAlex/Crossref connectivity check.")
    parser.add_argument(
        "--validate-skills-only",
        action="store_true",
        help="Validate .agents/skills/ contract only and exit.",
    )
    args = parser.parse_args(argv)
    root = args.root.resolve()

    if args.validate_skills_only:
        skills_dir = root / ".agents" / "skills"
        skills, errors = discover_skills(skills_dir)
        if errors or not skills:
            sys.stderr.write("Skills validation FAILED:\n")
            for err in errors or ["No skills discovered."]:
                sys.stderr.write(f"  - {err}\n")
            return 1
        sys.stdout.write(f"OK: {len(skills)} skills validated in {skills_dir}\n")
        return 0

    ok, output = run_env_check(root, skip_network=args.skip_network)
    sys.stdout.write(output)
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
