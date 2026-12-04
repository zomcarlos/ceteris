import io
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import urllib.error

from tools.query_openalex import (
    WorkRecord,
    build_cite_key,
    format_results_markdown,
    lookup_doi,
    main,
    normalize_doi,
    parse_crossref_work,
    parse_openalex_work,
    search_works,
    to_bibtex,
)


class TestQueryOpenAlex(unittest.TestCase):
    def test_normalize_doi(self) -> None:
        self.assertEqual(normalize_doi("https://doi.org/10.1257/aer.20190623"), "10.1257/aer.20190623")
        self.assertEqual(normalize_doi("DOI: 10.1093/qje/qjaa001 "), "10.1093/qje/qjaa001")

    def test_parse_openalex_and_format_bibtex(self) -> None:
        sample = {
            "id": "https://openalex.org/W3124567890",
            "title": "The Effect of Market Power & Regulation",
            "publication_year": 2022,
            "doi": "https://doi.org/10.1086/718000",
            "cited_by_count": 48,
            "authorships": [
                {"author": {"display_name": "João Silva"}},
                {"author": {"display_name": "Maria Souza"}},
            ],
            "primary_location": {
                "landing_page_url": "https://doi.org/10.1086/718000",
                "source": {"display_name": "Journal of Political Economy"},
            },
            "biblio": {"volume": "130", "issue": "4", "first_page": "801", "last_page": "845"},
        }
        work = parse_openalex_work(sample)
        self.assertEqual(build_cite_key(work), "silva2022effect")
        bib = to_bibtex(work)
        self.assertIn("@article{silva2022effect,", bib)
        self.assertIn(r"Market Power \& Regulation", bib)
        self.assertIn("doi = {10.1086/718000}", bib)
        self.assertIn("pages = {801--845}", bib)

    def test_crossref_fallback_on_search_and_doi_lookup(self) -> None:
        crossref_item = {
            "title": ["Instrumental Variables in Industrial Organization"],
            "author": [{"family": "Berry", "given": "Steven"}],
            "published-print": {"date-parts": [[1994, 7]]},
            "container-title": ["RAND Journal of Economics"],
            "volume": "25",
            "issue": "2",
            "page": "242-262",
            "DOI": "10.2307/2555829",
            "is-referenced-by-count": 5200,
        }
        work = parse_crossref_work(crossref_item)
        self.assertEqual(work.year, "1994")
        self.assertEqual(work.pages, "242--262")

        with patch("tools.query_openalex._fetch_json") as mock_fetch:
            mock_fetch.return_value = {"message": crossref_item}
            res = lookup_doi("https://doi.org/10.2307/2555829")
            self.assertEqual(len(res), 1)
            md = format_results_markdown(res)
            self.assertIn("berry1994instrumental", md)

        with patch("tools.query_openalex._fetch_json") as mock_fetch:
            mock_fetch.side_effect = [
                urllib.error.URLError("openalex indisponivel"),
                {"message": {"items": [crossref_item]}},
            ]
            res = search_works("berry 1994", limit=1)
            self.assertEqual(len(res), 1)
            self.assertEqual(res[0].doi, "10.2307/2555829")

    def test_append_bibtex_deduplicates_doi(self) -> None:
        fake_work = WorkRecord(
            title="Estimating Production Functions",
            authors=["Olley, Steven", "Pakes, Ariel"],
            year="1996",
            venue="Econometrica",
            volume="64",
            issue="6",
            pages="1263--1297",
            doi="10.2307/2171831",
            url="https://doi.org/10.2307/2171831",
            citations=8500,
            source_id="10.2307/2171831",
        )
        with tempfile.TemporaryDirectory() as tmp:
            bib_path = Path(tmp) / "refs.bib"
            with patch("tools.query_openalex.search_works", return_value=[fake_work]):
                with patch("sys.stdout", io.StringIO()):
                    self.assertEqual(main(["--query", "olley pakes", "--append", "1", "--bib", str(bib_path)]), 0)
                    self.assertEqual(main(["--query", "olley pakes", "--append", "1", "--bib", str(bib_path)]), 0)
            bib_content = bib_path.read_text(encoding="utf-8")
            self.assertEqual(bib_content.count("@article{"), 1)
            self.assertIn("10.2307/2171831", bib_content)


if __name__ == "__main__":
    unittest.main()
