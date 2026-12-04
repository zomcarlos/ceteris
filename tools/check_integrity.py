#!/usr/bin/env python3
"""Standalone deterministic Integrity Gate (PASS / VETO) for Ceteris (stdlib only)."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path
import re
import sys

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from tools.check_ai_cliches import ClicheMatch, load_dictionary, scan_text
from tools.check_bib import CitationRef, extract_citations_from_text, parse_bib

HUMAN_TAG_RE = re.compile(r"\[(?:HUMAN REWRITE|REESCRITA HUMANA)[^\]]*\]", re.IGNORECASE)
TBD_TOKEN_RE = re.compile(r"(?<!\w)TBD(?!\w)")
COMMENT_RE = re.compile(r"(?<!\\)%.*")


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


def collect_project_tex(root: Path) -> list[Path]:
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
        if HUMAN_TAG_RE.search(raw_line):
            issues.append(
                MarkerIssue(
                    file=source_name,
                    line=line_no,
                    kind="HUMAN_REWRITE",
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
    tex_files = collect_project_tex(root)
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
        f"Ceteris Integrity Gate — Scanned {report.tex_count} .tex file(s)",
        "-" * 64,
        f"[{'PASS' if bib_ok else 'VETO'}] 1. Bibliography (refs.bib + DOI/URL)",
    ]
    for ref in report.orphan_citations:
        lines.append(f"       - {ref.file}:{ref.line}: orphan citation '\\cite{{{ref.key}}}' missing from paper/refs.bib")
    for ref in report.missing_id_citations:
        lines.append(f"       - {ref.file}:{ref.line}: cited key '{ref.key}' lacks 'doi' or 'url' in paper/refs.bib")

    lines.append(f"[{'PASS' if markers_ok else 'VETO'}] 2. Pending Markers ([HUMAN REWRITE] / TBD)")
    for issue in report.marker_issues:
        lines.append(f"       - {issue.file}:{issue.line}: [{issue.kind}] {issue.snippet}")

    lines.append(f"[{'PASS' if cliches_ok else 'VETO'}] 3. AI Lexical Clichés (EN-US / PT-BR)")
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
        lines.append(f"VERDICT: VETO ({total_issues} violation(s) blocking progression)")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run deterministic Ceteris Integrity Gate (PASS/VETO).")
    parser.add_argument("--root", type=Path, default=Path("."), help="Project root directory.")
    parser.add_argument("--cliche-config", type=Path, default=None, help="Optional custom cliché JSON.")
    args = parser.parse_args(argv)

    report = run_integrity_check(args.root.resolve(), cliche_config=args.cliche_config)
    sys.stdout.write(format_integrity_report(report))
    return 0 if report.passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
