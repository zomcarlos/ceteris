#!/usr/bin/env python3
"""Validador deterministico de citacoes LaTeX contra BibTeX (RFC-001)."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path
import re
import sys

COMMENT_RE = re.compile(r"(?<!\\)%.*")
CITE_RE = re.compile(
    r"\\(?P<cmd>cite[tp]?|citeal[pt]|citeauthor|citeyear(?:par)?|parencite|textcite|autocite|nocite)"
    r"\*?(?:\s*\[[^\]]*\])*\{(?P<keys>[^}]+)\}"
)
ENTRY_HEAD_RE = re.compile(r"@(?P<type>[A-Za-z]+)\s*(?P<open>[{(])")
IGNORED_ENTRY_TYPES = {"comment", "preamble", "string"}


@dataclass(frozen=True)
class CitationRef:
    key: str
    file: str
    line: int


@dataclass(frozen=True)
class BibEntry:
    key: str
    entry_type: str
    fields: dict[str, str]

    @property
    def has_identifier(self) -> bool:
        return bool(self.fields.get("doi", "").strip() or self.fields.get("url", "").strip())


def strip_latex_comments(text: str) -> str:
    return "\n".join(COMMENT_RE.sub("", line) for line in text.splitlines())


def extract_citations_from_text(text: str, source_name: str) -> list[CitationRef]:
    clean = strip_latex_comments(text)
    refs: list[CitationRef] = []
    for match in CITE_RE.finditer(clean):
        line_no = clean.count("\n", 0, match.start()) + 1
        for raw_key in match.group("keys").split(","):
            key = raw_key.strip()
            if key and key != "*":
                refs.append(CitationRef(key=key, file=source_name, line=line_no))
    return refs


def _read_balanced(text: str, pos: int, open_ch: str, close_ch: str) -> tuple[str, int]:
    depth = 1
    i = pos
    n = len(text)
    while i < n and depth > 0:
        ch = text[i]
        if ch == "\\" and i + 1 < n:
            i += 2
            continue
        if ch == open_ch:
            depth += 1
        elif ch == close_ch:
            depth -= 1
        i += 1
    return text[pos : max(pos, i - 1)], i


def _parse_fields(body: str) -> dict[str, str]:
    fields: dict[str, str] = {}
    i = 0
    n = len(body)
    while i < n:
        while i < n and body[i] in " \t\r\n,":
            i += 1
        if i >= n:
            break
        name_match = re.match(r"([A-Za-z_][A-Za-z0-9_:-]*)\s*=\s*", body[i:])
        if not name_match:
            next_comma = body.find(",", i)
            if next_comma == -1:
                break
            i = next_comma + 1
            continue
        field_name = name_match.group(1).lower()
        i += name_match.end()
        if i >= n:
            break
        if body[i] == "{":
            val, i = _read_balanced(body, i + 1, "{", "}")
        elif body[i] == '"':
            start = i + 1
            i += 1
            while i < n:
                if body[i] == "\\" and i + 1 < n:
                    i += 2
                    continue
                if body[i] == '"':
                    break
                i += 1
            val = body[start:i]
            i += 1
        else:
            start = i
            while i < n and body[i] not in ",\r\n":
                i += 1
            val = body[start:i]
        fields[field_name] = " ".join(val.split())
    return fields


def parse_bib(text: str) -> dict[str, BibEntry]:
    entries: dict[str, BibEntry] = {}
    pos = 0
    while True:
        match = ENTRY_HEAD_RE.search(text, pos)
        if not match:
            break
        entry_type = match.group("type").lower()
        open_ch = match.group("open")
        close_ch = "}" if open_ch == "{" else ")"
        raw_inside, pos = _read_balanced(text, match.end(), open_ch, close_ch)
        if entry_type in IGNORED_ENTRY_TYPES:
            continue
        comma_idx = raw_inside.find(",")
        if comma_idx == -1:
            continue
        key = raw_inside[:comma_idx].strip()
        if not key:
            continue
        fields = _parse_fields(raw_inside[comma_idx + 1 :])
        entries[key] = BibEntry(key=key, entry_type=entry_type, fields=fields)
    return entries


def audit_bibliography(tex_files: list[Path], bib_path: Path) -> tuple[bool, str]:
    citations: list[CitationRef] = []
    for tex_file in sorted(tex_files):
        if tex_file.is_file():
            citations.extend(
                extract_citations_from_text(tex_file.read_text(encoding="utf-8"), tex_file.as_posix())
            )

    bib_entries = parse_bib(bib_path.read_text(encoding="utf-8")) if bib_path.is_file() else {}

    orphans: list[CitationRef] = []
    missing_id: list[CitationRef] = []
    for ref in citations:
        entry = bib_entries.get(ref.key)
        if entry is None:
            orphans.append(ref)
        elif not entry.has_identifier:
            missing_id.append(ref)

    passed = not orphans and not missing_id
    verdict = "PASS" if passed else "VETO"
    unique_keys = sorted({c.key for c in citations})

    lines = [
        "# Auditoria Bibliográfica (`check_bib.py`)",
        "",
        f"- **Status:** `{verdict}`",
        f"- **Arquivos `.tex` inspecionados:** {len(tex_files)}",
        f"- **Ocorrências de citação:** {len(citations)} ({len(unique_keys)} chaves únicas)",
        f"- **Entradas em `{bib_path.as_posix()}`:** {len(bib_entries)}",
        "",
    ]

    if passed:
        lines.append("Nenhuma violação bibliográfica encontrada.")
    else:
        if orphans:
            lines.append("## Chaves Órfãs (ausentes em `refs.bib`)")
            for ref in orphans:
                lines.append(f"- `{ref.file}:{ref.line}` -> `{ref.key}`")
            lines.append("")
        if missing_id:
            lines.append("## Entradas Citadas sem `doi` ou `url`")
            seen: set[str] = set()
            for ref in missing_id:
                if ref.key not in seen:
                    seen.add(ref.key)
                    lines.append(f"- `{ref.key}` (primeira citação em `{ref.file}:{ref.line}`)")
            lines.append("")

    return passed, "\n".join(lines).rstrip() + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Valida citacoes LaTeX contra paper/refs.bib.")
    parser.add_argument(
        "--tex-dir",
        type=Path,
        default=Path("paper/sections"),
        help="Diretorio contendo arquivos .tex (padrao: paper/sections).",
    )
    parser.add_argument(
        "--tex",
        type=Path,
        action="append",
        default=[],
        help="Arquivo .tex adicional para inspecionar (pode ser repetido).",
    )
    parser.add_argument(
        "--bib",
        type=Path,
        default=Path("paper/refs.bib"),
        help="Caminho para o arquivo BibTeX (padrao: paper/refs.bib).",
    )
    args = parser.parse_args(argv)

    tex_files: list[Path] = []
    if args.tex_dir.is_dir():
        tex_files.extend(sorted(args.tex_dir.glob("*.tex")))
    main_tex = args.tex_dir.parent / "main.tex"
    if main_tex.is_file() and main_tex not in tex_files:
        tex_files.append(main_tex)
    for extra in args.tex:
        if extra not in tex_files:
            tex_files.append(extra)

    passed, report = audit_bibliography(tex_files, args.bib)
    sys.stdout.write(report)
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
