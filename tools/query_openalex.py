#!/usr/bin/env python3
"""Zero-cost OpenAlex and Crossref client with clean BibTeX generation."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
import json
import os
from pathlib import Path
import re
import sys
import unicodedata
import urllib.error
import urllib.parse
import urllib.request

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from tools.check_bib import parse_bib

STOPWORDS = {"the", "a", "an", "of", "in", "on", "for", "and", "to", "with", "o", "a", "os", "as", "de", "do", "da", "em"}


@dataclass(frozen=True)
class WorkRecord:
    title: str
    authors: list[str]
    year: str
    venue: str
    volume: str
    issue: str
    pages: str
    doi: str
    url: str
    citations: int
    source_id: str


def normalize_doi(raw: str) -> str:
    cleaned = raw.strip()
    cleaned = re.sub(r"^https?://(?:dx\.)?doi\.org/", "", cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r"^doi:\s*", "", cleaned, flags=re.IGNORECASE)
    return cleaned.strip()


def _ascii_slug(text: str) -> str:
    norm = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    return re.sub(r"[^a-z0-9]", "", norm.lower())


def _escape_bibtex(text: str) -> str:
    cleaned = text.replace("\u2019", "'").replace("\u2018", "'").replace("\u2013", "--").replace("\u2014", "---")
    return cleaned.replace("&", r"\&").replace("%", r"\%")


def build_cite_key(work: WorkRecord) -> str:
    surname = "anon"
    if work.authors:
        first_author = work.authors[0]
        parts = [p.strip() for p in first_author.split(",") if p.strip()]
        raw_surname = parts[0] if "," in first_author else first_author.split()[-1]
        surname = _ascii_slug(raw_surname) or "anon"

    year = re.sub(r"[^0-9]", "", work.year)[:4] or "nd"
    word = "work"
    for token in re.findall(r"[A-Za-zÀ-ÿ0-9]+", work.title):
        slug = _ascii_slug(token)
        if slug and slug not in STOPWORDS and len(slug) > 2:
            word = slug
            break
    return f"{surname}{year}{word}"


def to_bibtex(work: WorkRecord, key: str | None = None) -> str:
    cite_key = key or build_cite_key(work)
    entry_type = "article" if work.venue else "misc"
    authors_str = " and ".join(work.authors) if work.authors else "Unknown"
    url_val = f"https://doi.org/{work.doi}" if work.doi else work.url

    fields: list[tuple[str, str]] = [
        ("author", _escape_bibtex(authors_str)),
        ("title", "{" + _escape_bibtex(work.title) + "}"),
        ("year", work.year or "n.d."),
    ]
    if work.venue:
        fields.append(("journal", _escape_bibtex(work.venue)))
    if work.volume:
        fields.append(("volume", work.volume))
    if work.issue:
        fields.append(("number", work.issue))
    if work.pages:
        fields.append(("pages", work.pages))
    if work.doi:
        fields.append(("doi", work.doi))
    if url_val:
        fields.append(("url", url_val))

    body = ",\n".join(f"  {k} = {{{v}}}" for k, v in fields)
    return f"@{entry_type}{{{cite_key},\n{body}\n}}"


def parse_openalex_work(item: dict) -> WorkRecord:
    title = (item.get("title") or item.get("display_name") or "Untitled").strip()
    authors: list[str] = []
    for auth in item.get("authorships") or []:
        name = ((auth.get("author") or {}).get("display_name") or "").strip()
        if name:
            tokens = name.split()
            authors.append(f"{tokens[-1]}, {' '.join(tokens[:-1])}" if len(tokens) > 1 else name)

    year = str(item.get("publication_year") or "")
    loc = item.get("primary_location") or {}
    source = loc.get("source") or {}
    venue = (source.get("display_name") or "").strip()

    biblio = item.get("biblio") or {}
    volume = str(biblio.get("volume") or "").strip()
    issue = str(biblio.get("issue") or "").strip()
    first_page = str(biblio.get("first_page") or "").strip()
    last_page = str(biblio.get("last_page") or "").strip()
    pages = f"{first_page}--{last_page}" if first_page and last_page and first_page != last_page else first_page

    raw_doi = str(item.get("doi") or "")
    doi = normalize_doi(raw_doi) if raw_doi else ""
    oa_id = str(item.get("id") or "").strip()
    landing = str(loc.get("landing_page_url") or oa_id).strip()
    citations = int(item.get("cited_by_count") or 0)

    return WorkRecord(
        title=title,
        authors=authors,
        year=year,
        venue=venue,
        volume=volume,
        issue=issue,
        pages=pages,
        doi=doi,
        url=landing,
        citations=citations,
        source_id=oa_id or doi,
    )


def parse_crossref_work(msg: dict) -> WorkRecord:
    titles = msg.get("title") or []
    title = (titles[0] if titles else "Untitled").strip()

    authors: list[str] = []
    for auth in msg.get("author") or []:
        family = (auth.get("family") or "").strip()
        given = (auth.get("given") or "").strip()
        if family and given:
            authors.append(f"{family}, {given}")
        elif family or given:
            authors.append(family or given)

    year = ""
    for date_key in ("published-print", "published-online", "issued"):
        parts = ((msg.get(date_key) or {}).get("date-parts") or [[]])[0]
        if parts and parts[0]:
            year = str(parts[0])
            break

    containers = msg.get("container-title") or []
    venue = (containers[0] if containers else "").strip()
    volume = str(msg.get("volume") or "").strip()
    issue = str(msg.get("issue") or "").strip()
    pages = str(msg.get("page") or "").strip().replace("-", "--")
    pages = re.sub(r"-{3,}", "--", pages)
    doi = normalize_doi(str(msg.get("DOI") or ""))
    url = str(msg.get("URL") or (f"https://doi.org/{doi}" if doi else "")).strip()
    citations = int(msg.get("is-referenced-by-count") or 0)

    return WorkRecord(
        title=title,
        authors=authors,
        year=year,
        venue=venue,
        volume=volume,
        issue=issue,
        pages=pages,
        doi=doi,
        url=url,
        citations=citations,
        source_id=doi or url,
    )


def _fetch_json(url: str, mailto: str, timeout: float) -> dict:
    ua = "ceteris/0.3.0"
    if mailto:
        ua += f" (mailto:{mailto})"
    req = urllib.request.Request(url, headers={"User-Agent": ua, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def lookup_doi(doi: str, mailto: str = "", timeout: float = 15.0) -> list[WorkRecord]:
    clean_doi = normalize_doi(doi)
    encoded = urllib.parse.quote(clean_doi, safe="")
    try:
        data = _fetch_json(f"https://api.crossref.org/works/{encoded}", mailto, timeout)
        return [parse_crossref_work(data["message"])]
    except (urllib.error.URLError, KeyError, json.JSONDecodeError, TimeoutError):
        oa_url = f"https://api.openalex.org/works/https://doi.org/{encoded}"
        data = _fetch_json(oa_url, mailto, timeout)
        return [parse_openalex_work(data)]


def search_works(query: str, limit: int = 5, mailto: str = "", timeout: float = 15.0) -> list[WorkRecord]:
    params = {"search": query, "per-page": str(max(1, min(limit, 25)))}
    if mailto:
        params["mailto"] = mailto
    oa_url = f"https://api.openalex.org/works?{urllib.parse.urlencode(params)}"
    try:
        data = _fetch_json(oa_url, mailto, timeout)
        return [parse_openalex_work(item) for item in data.get("results") or []]
    except (urllib.error.URLError, KeyError, json.JSONDecodeError, TimeoutError):
        cr_params = {"query": query, "rows": str(max(1, min(limit, 25)))}
        if mailto:
            cr_params["mailto"] = mailto
        cr_url = f"https://api.crossref.org/works?{urllib.parse.urlencode(cr_params)}"
        data = _fetch_json(cr_url, mailto, timeout)
        items = (data.get("message") or {}).get("items") or []
        return [parse_crossref_work(item) for item in items]


def format_results_markdown(works: list[WorkRecord]) -> str:
    if not works:
        return "No results found.\n"
    blocks: list[str] = []
    used_keys: set[str] = set()
    for idx, w in enumerate(works, start=1):
        base_key = build_cite_key(w)
        key = base_key
        suffix = ord("a")
        while key in used_keys:
            key = f"{base_key}{chr(suffix)}"
            suffix += 1
        used_keys.add(key)

        authors_short = "; ".join(w.authors[:4]) + (" et al." if len(w.authors) > 4 else "")
        blocks.append(
            f"### {idx}. {w.title}\n"
            f"- **Authors:** {authors_short or 'N/A'}\n"
            f"- **Year / Venue:** {w.year or 'N/A'} — {w.venue or 'Working Paper / Other'}\n"
            f"- **Citations:** {w.citations} | **DOI:** `{w.doi or 'N/A'}`\n\n"
            f"```bibtex\n{to_bibtex(w, key=key)}\n```"
        )
    return "\n\n".join(blocks) + "\n"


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
    base_key = cite_key
    suffix = ord("a")
    while cite_key in entries:
        cite_key = f"{base_key}{chr(suffix)}"
        suffix += 1
        entry_str = to_bibtex(work, key=cite_key)

    bib_path.parent.mkdir(parents=True, exist_ok=True)
    prefix = "" if not existing_text or existing_text.endswith("\n\n") else ("\n" if existing_text.endswith("\n") else "\n\n")
    bib_path.write_text(existing_text + prefix + entry_str + "\n", encoding="utf-8")
    return True, cite_key


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Free OpenAlex/Crossref query with BibTeX output.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--query", "-q", help="Bibliographic search query.")
    group.add_argument("--doi", "-d", help="Exact DOI for metadata validation and BibTeX export.")
    parser.add_argument("--limit", "-n", type=int, default=5, help="Max results (default: 5).")
    parser.add_argument(
        "--append",
        type=int,
        default=None,
        metavar="INDEX",
        help="Append 1-based result index to target .bib file with DOI deduplication.",
    )
    parser.add_argument(
        "--bib",
        type=Path,
        default=Path("paper/refs.bib"),
        help="Target .bib path when using --append (default: paper/refs.bib).",
    )
    parser.add_argument(
        "--mailto",
        default=os.environ.get("OPENALEX_MAILTO", ""),
        help="Optional email for OpenAlex/Crossref polite pool.",
    )
    parser.add_argument("--timeout", type=float, default=15.0, help="HTTP timeout in seconds.")
    args = parser.parse_args(argv)

    try:
        works = (
            lookup_doi(args.doi, mailto=args.mailto, timeout=args.timeout)
            if args.doi
            else search_works(args.query, limit=args.limit, mailto=args.mailto, timeout=args.timeout)
        )
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        sys.stderr.write(f"Error querying academic API: {exc}\n")
        return 1

    sys.stdout.write(format_results_markdown(works))
    if not works:
        return 1

    if args.append is not None:
        idx = args.append
        if not (1 <= idx <= len(works)):
            sys.stderr.write(f"Error: --append index {idx} out of range (1..{len(works)}).\n")
            return 1
        added, key = append_bibtex_entry(args.bib, works[idx - 1])
        if added:
            sys.stdout.write(f"\nAppended '@...{{{key}, ...}}' to {args.bib}\n")
        else:
            sys.stdout.write(f"\nSkipped: DOI already present in {args.bib} under key '{key}'.\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
