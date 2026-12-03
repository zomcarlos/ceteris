"""Unified Ceteris CLI wrapper (Python stdlib only)."""

from __future__ import annotations

import argparse
import os
from pathlib import Path
import sys
import urllib.error

from ceteris import __version__
from ceteris.runner import (
    append_bibtex_entry,
    discover_skills,
    ensure_project_tree,
    format_integrity_report,
    resolve_skills_dir,
    run_doctor,
    run_integrity_check,
)
from ceteris.state import DEFAULT_GATES, VALID_LANGUAGES, PaperState, dump_state, load_state, validate_state
from tools.query_openalex import format_results_markdown, lookup_doi, search_works


def _prompt_with_default(prompt: str, default: str) -> str:
    try:
        ans = input(f"{prompt} [{default}]: ").strip()
    except EOFError:
        return default
    return ans or default


def cmd_init(args: argparse.Namespace) -> int:
    root: Path = args.root.resolve()
    skills, _ = discover_skills(resolve_skills_dir(root))
    available_domains = sorted({s.code for s in skills if s.is_domain}) or ["TE", "EM", "DV", "EI"]

    state_path = root / "STATE.md"
    existing = PaperState()
    if state_path.is_file():
        try:
            existing = load_state(state_path)
        except ValueError:
            pass

    if args.non_interactive:
        paper_id = args.paper_id or existing.paper_id
        title = args.title or existing.title
        language = args.language or existing.language
        journal = args.journal or existing.target_journal
        jel_codes = args.jel if args.jel is not None else existing.jel_codes
        domains = [d.upper() for d in (args.domains if args.domains is not None else existing.active_domains)]
    else:
        paper_id = args.paper_id or _prompt_with_default("Paper ID (slug)", existing.paper_id)
        title = args.title or _prompt_with_default("Provisional Title", existing.title)
        language = args.language or _prompt_with_default("Language (en-US | pt-BR)", existing.language)
        journal = args.journal or _prompt_with_default("Target Journal", existing.target_journal)
        if args.jel is not None:
            jel_codes = args.jel
        else:
            raw_jel = _prompt_with_default("JEL Codes (comma-separated)", ", ".join(existing.jel_codes))
            jel_codes = [c.strip().upper() for c in raw_jel.split(",") if c.strip()]
        if args.domains is not None:
            domains = [d.upper() for d in args.domains]
        else:
            raw_dom = _prompt_with_default(
                f"Active Domains (max 2 from {', '.join(available_domains)})",
                ", ".join(existing.active_domains),
            )
            domains = [d.strip().upper() for d in raw_dom.split(",") if d.strip()]

    new_state = PaperState(
        paper_id=paper_id,
        title=title,
        language=language,
        target_journal=journal,
        jel_codes=jel_codes,
        active_domains=domains,
        current_phase=1,
        gates=dict(DEFAULT_GATES),
        body=existing.body,
    )

    errors = validate_state(new_state, set(available_domains))
    if errors:
        for err in errors:
            sys.stderr.write(f"Error: {err}\n")
        return 1

    created_dirs = ensure_project_tree(root)
    dump_state(new_state, state_path)

    sys.stdout.write(f"Initialized STATE.md at {state_path}\n")
    if created_dirs:
        sys.stdout.write(f"Created directories: {', '.join(created_dirs)}\n")
    else:
        sys.stdout.write("Project directory structure verified.\n")
    return 0


def cmd_status(args: argparse.Namespace) -> int:
    root: Path = args.root.resolve()
    state_path = root / "STATE.md"
    try:
        state = load_state(state_path)
    except (FileNotFoundError, ValueError) as exc:
        sys.stderr.write(f"Error: {exc}\n")
        return 1

    skills, _ = discover_skills(resolve_skills_dir(root))
    valid_domains = {s.code for s in skills if s.is_domain} if skills else None
    warnings = validate_state(state, valid_domains)

    dom_str = ", ".join(state.active_domains) if state.active_domains else "(none)"
    jel_str = ", ".join(state.jel_codes) if state.jel_codes else "(none)"

    lines = [
        "Ceteris Paper Status",
        "=" * 56,
        f"Paper ID       : {state.paper_id}",
        f"Title          : {state.title}",
        f"Language       : {state.language}",
        f"Target Journal : {state.target_journal}",
        f"JEL Codes      : {jel_str}",
        f"Active Domains : {dom_str}",
        f"Current Phase  : {state.current_phase}",
        "-" * 56,
        f"{'Gate':<28} | {'Status':<12}",
        "-" * 56,
    ]
    for gate_name, status in state.gates.items():
        lines.append(f"{gate_name:<28} | {status:<12}")
    lines.append("=" * 56)

    if warnings:
        lines.append("Validation Warnings:")
        for w in warnings:
            lines.append(f"  - {w}")

    sys.stdout.write("\n".join(lines) + "\n")
    return 1 if warnings else 0


def cmd_check(args: argparse.Namespace) -> int:
    root: Path = args.root.resolve()
    report = run_integrity_check(root, cliche_config=args.cliche_config)
    sys.stdout.write(format_integrity_report(report))
    return 0 if report.passed else 1


def cmd_search(args: argparse.Namespace) -> int:
    if not args.query and not args.doi:
        sys.stderr.write("Error: provide a search query or --doi.\n")
        return 1

    try:
        works = (
            lookup_doi(args.doi, mailto=args.mailto, timeout=args.timeout)
            if args.doi
            else search_works(args.query, limit=args.limit, mailto=args.mailto, timeout=args.timeout)
        )
    except (urllib.error.URLError, TimeoutError, ValueError) as exc:
        sys.stderr.write(f"Error querying OpenAlex/Crossref: {exc}\n")
        return 1

    sys.stdout.write(format_results_markdown(works))
    if not works:
        return 1

    if args.append is not None:
        idx = args.append
        if not (1 <= idx <= len(works)):
            sys.stderr.write(f"Error: --append index {idx} out of range (1..{len(works)}).\n")
            return 1
        bib_path = args.bib if args.bib.is_absolute() else (args.root.resolve() / args.bib)
        added, key = append_bibtex_entry(bib_path, works[idx - 1])
        if added:
            sys.stdout.write(f"\nAppended '@...{{{key}, ...}}' to {bib_path}\n")
        else:
            sys.stdout.write(f"\nSkipped: DOI already present in {bib_path} under key '{key}'.\n")
    return 0


def cmd_skills(args: argparse.Namespace) -> int:
    root: Path = args.root.resolve()
    skills_dir = resolve_skills_dir(root)
    skills, errors = discover_skills(skills_dir)

    if args.skills_action == "validate":
        if errors or not skills:
            sys.stderr.write("Skills validation FAILED:\n")
            for err in errors or ["No skills discovered."]:
                sys.stderr.write(f"  - {err}\n")
            return 1
        sys.stdout.write(f"OK: {len(skills)} skills validated successfully in {skills_dir}\n")
        return 0

    active_domains: set[str] = set()
    state_path = root / "STATE.md"
    if state_path.is_file():
        try:
            active_domains = set(load_state(state_path).active_domains)
        except ValueError:
            pass

    core_skills = [s for s in skills if not s.is_domain]
    domain_skills = [s for s in skills if s.is_domain]

    lines = [
        f"Installed Skills ({len(skills)} total) — {skills_dir}",
        "=" * 78,
        "Core Process & Gate Skills:",
    ]
    for s in sorted(core_skills, key=lambda item: (item.phase == "gate", item.phase, item.slug)):
        lines.append(f"  [{s.code:<2}] {s.slug:<28} (phase: {s.phase:<4} | {s.subagent})")

    lines.append("")
    lines.append("Domain Skills (injectable via STATE.md active_domains):")
    for s in sorted(domain_skills, key=lambda item: item.code):
        badge = "ACTIVE" if s.code in active_domains else "inactive"
        lines.append(f"  [{s.code:<2}] {s.slug:<28} [{badge:<8}] — {s.description}")

    if errors:
        lines.append("")
        lines.append("Contract Warnings:")
        for err in errors:
            lines.append(f"  ! {err}")

    sys.stdout.write("\n".join(lines) + "\n")
    return 1 if errors else 0


def cmd_doctor(args: argparse.Namespace) -> int:
    ok, output = run_doctor(args.root.resolve(), skip_network=args.skip_network)
    sys.stdout.write(output)
    return 0 if ok else 1


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ceteris",
        description="Ceteris — Artifact-driven multi-agent CLI for rigorous economic research.",
    )
    parser.add_argument("--version", action="version", version=f"ceteris {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    p_init = sub.add_parser("init", help="Initialize or reset STATE.md and verify repository folders.")
    p_init.add_argument("--root", type=Path, default=Path("."), help="Project root directory.")
    p_init.add_argument("--paper-id", help="Short slug identifier for the paper.")
    p_init.add_argument("--title", help="Provisional paper title.")
    p_init.add_argument("--language", choices=sorted(VALID_LANGUAGES), help="Manuscript language.")
    p_init.add_argument("--journal", help="Target journal name.")
    p_init.add_argument("--jel", nargs="*", default=None, help="JEL classification codes.")
    p_init.add_argument("--domains", nargs="*", default=None, help="Active domain codes (max 2).")
    p_init.add_argument("--non-interactive", action="store_true", help="Do not prompt for missing fields.")
    p_init.set_defaults(func=cmd_init)

    p_status = sub.add_parser("status", help="Display current phase, active domains, and gate statuses.")
    p_status.add_argument("--root", type=Path, default=Path("."), help="Project root directory.")
    p_status.set_defaults(func=cmd_status)

    p_check = sub.add_parser("check", help="Run deterministic Integrity Gate (IN) locally.")
    p_check.add_argument("--root", type=Path, default=Path("."), help="Project root directory.")
    p_check.add_argument("--cliche-config", type=Path, default=None, help="Optional custom cliché JSON.")
    p_check.set_defaults(func=cmd_check)

    p_search = sub.add_parser("search", help="Search OpenAlex/Crossref and optionally append BibTeX.")
    p_search.add_argument("query", nargs="?", default="", help="Search query terms.")
    p_search.add_argument("--doi", default="", help="Exact DOI lookup.")
    p_search.add_argument("--limit", "-n", type=int, default=5, help="Max results (default: 5).")
    p_search.add_argument(
        "--append",
        type=int,
        default=None,
        metavar="INDEX",
        help="Append 1-based result index to paper/refs.bib.",
    )
    p_search.add_argument("--bib", type=Path, default=Path("paper/refs.bib"), help="Target .bib path.")
    p_search.add_argument("--root", type=Path, default=Path("."), help="Project root directory.")
    p_search.add_argument("--mailto", default=os.environ.get("OPENALEX_MAILTO", ""), help="Polite pool email.")
    p_search.add_argument("--timeout", type=float, default=15.0, help="HTTP timeout in seconds.")
    p_search.set_defaults(func=cmd_search)

    p_skills = sub.add_parser("skills", help="List or validate installed Core and Domain skills.")
    p_skills.add_argument("skills_action", nargs="?", choices=["list", "validate"], default="list")
    p_skills.add_argument("--root", type=Path, default=Path("."), help="Project root directory.")
    p_skills.set_defaults(func=cmd_skills)

    p_doctor = sub.add_parser("doctor", help="Check Python, Git, LaTeX, OpenAlex, and skill schemas.")
    p_doctor.add_argument("--root", type=Path, default=Path("."), help="Project root directory.")
    p_doctor.add_argument("--skip-network", action="store_true", help="Skip live OpenAlex ping.")
    p_doctor.set_defaults(func=cmd_doctor)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    raise SystemExit(main())
