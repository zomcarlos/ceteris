#!/usr/bin/env python3
"""Detector lexical configuravel de cliches de LLM em PT-BR e EN-US (RFC-001)."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
import json
from pathlib import Path
import re
import sys

COMMENT_RE = re.compile(r"(?<!\\)%.*")

DEFAULT_CLICHES: dict[str, list[str]] = {
    "pt-BR": [
        "vale ressaltar que",
        "vale destacar que",
        "cabe ressaltar que",
        "cabe destacar que",
        "é crucial destacar",
        "é importante salientar",
        "é fundamental destacar",
        "nesse sentido",
        "neste sentido",
        "desempenha um papel fundamental",
        "desempenha um papel crucial",
        "no que tange",
        "à luz do exposto",
        "em suma",
        "cenário em constante evolução",
        "mosaico complexo",
        "lançar luz sobre",
    ],
    "en-US": [
        "delve into",
        "delves into",
        "delving into",
        "tapestry",
        "pivotal",
        "it is worth noting",
        "it is crucial to note",
        "it is important to highlight",
        "plays a fundamental role",
        "plays a crucial role",
        "plays a pivotal role",
        "shed light on",
        "sheds light on",
        "testament to",
        "ever-evolving landscape",
        "in conclusion,",
        "moreover, it is important",
        "underscores the importance",
    ],
}


@dataclass(frozen=True)
class ClicheMatch:
    file: str
    line: int
    language: str
    phrase: str
    snippet: str


def load_dictionary(config_path: Path | None, merge_defaults: bool = True) -> dict[str, list[str]]:
    base = {lang: list(terms) for lang, terms in DEFAULT_CLICHES.items()} if merge_defaults else {}
    if config_path is None:
        return base
    custom = json.loads(config_path.read_text(encoding="utf-8"))
    for lang, terms in custom.items():
        if not isinstance(terms, list):
            raise ValueError(f"Lista invalida para o idioma '{lang}' em {config_path}")
        existing = {t.lower() for t in base.get(lang, [])}
        merged = list(base.get(lang, []))
        for term in terms:
            t_str = str(term).strip()
            if t_str and t_str.lower() not in existing:
                merged.append(t_str)
                existing.add(t_str.lower())
        base[lang] = merged
    return base


def _compile_patterns(dictionary: dict[str, list[str]]) -> list[tuple[str, str, re.Pattern[str]]]:
    compiled: list[tuple[str, str, re.Pattern[str]]] = []
    for lang, phrases in dictionary.items():
        for phrase in phrases:
            escaped = re.escape(phrase)
            left = r"(?<!\w)" if phrase[0].isalnum() else ""
            right = r"(?!\w)" if phrase[-1].isalnum() else ""
            compiled.append((lang, phrase, re.compile(f"{left}{escaped}{right}", re.IGNORECASE)))
    return compiled


def scan_text(text: str, source_name: str, dictionary: dict[str, list[str]] | None = None) -> list[ClicheMatch]:
    active_dict = dictionary if dictionary is not None else DEFAULT_CLICHES
    patterns = _compile_patterns(active_dict)
    matches: list[ClicheMatch] = []

    for line_no, raw_line in enumerate(text.splitlines(), start=1):
        clean_line = COMMENT_RE.sub("", raw_line).strip()
        if not clean_line:
            continue
        for lang, phrase, regex in patterns:
            if regex.search(clean_line):
                matches.append(
                    ClicheMatch(
                        file=source_name,
                        line=line_no,
                        language=lang,
                        phrase=phrase,
                        snippet=clean_line[:120],
                    )
                )
    return matches


def collect_tex_files(targets: list[Path]) -> list[Path]:
    if not targets:
        default_dir = Path("paper/sections")
        files = sorted(default_dir.glob("*.tex")) if default_dir.is_dir() else []
        main_tex = Path("paper/main.tex")
        if main_tex.is_file():
            files.append(main_tex)
        return files

    collected: list[Path] = []
    for target in targets:
        if target.is_dir():
            collected.extend(sorted(target.rglob("*.tex")))
        elif target.is_file():
            collected.append(target)
    return collected


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Detecta cliches lexicais de IA em arquivos .tex.")
    parser.add_argument("paths", nargs="*", type=Path, help="Arquivos ou diretorios .tex (padrao: paper/sections).")
    parser.add_argument("--config", type=Path, default=None, help="JSON opcional com cliches extras ou customizados.")
    parser.add_argument(
        "--replace-defaults",
        action="store_true",
        help="Usar apenas os termos de --config em vez de mesclar com o dicionario padrao.",
    )
    args = parser.parse_args(argv)

    dictionary = load_dictionary(args.config, merge_defaults=not args.replace_defaults)
    files = collect_tex_files(args.paths)

    all_matches: list[ClicheMatch] = []
    for tex_file in files:
        all_matches.extend(scan_text(tex_file.read_text(encoding="utf-8"), tex_file.as_posix(), dictionary))

    if not all_matches:
        sys.stdout.write(f"OK: 0 clichês detectados em {len(files)} arquivo(s).\n")
        return 0

    sys.stdout.write(f"ALERTA: {len(all_matches)} clichê(s) de IA detectado(s):\n")
    for m in all_matches:
        sys.stdout.write(f"{m.file}:{m.line}: [{m.language}] \"{m.phrase}\" -> {m.snippet}\n")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
