import io
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from ceteris.cli import main
from ceteris.state import load_state
from tools.query_openalex import WorkRecord

REPO_ROOT = Path(__file__).resolve().parents[2]


class TestCeterisCli(unittest.TestCase):
    def test_init_status_and_clean_check(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            code = main(
                [
                    "init",
                    "--root",
                    str(root),
                    "--paper-id",
                    "credit-2026",
                    "--title",
                    "Rural Credit and Productivity",
                    "--language",
                    "en-US",
                    "--journal",
                    "Journal of Development Economics",
                    "--jel",
                    "O13",
                    "Q14",
                    "--domains",
                    "DV",
                    "EM",
                    "--non-interactive",
                ]
            )
            self.assertEqual(code, 0)
            st = load_state(root / "STATE.md")
            self.assertEqual(st.paper_id, "credit-2026")
            self.assertEqual(st.active_domains, ["DV", "EM"])
            self.assertEqual(st.jel_codes, ["O13", "Q14"])
            self.assertTrue((root / "paper" / "sections").is_dir())

            buf = io.StringIO()
            with patch("sys.stdout", buf):
                self.assertEqual(main(["status", "--root", str(root)]), 0)
            self.assertIn("credit-2026", buf.getvalue())
            self.assertIn("DV, EM", buf.getvalue())

            (root / "paper" / "refs.bib").write_text(
                "@article{callaway2021,\n  author={Callaway, B.},\n  title={DiD},\n  year={2021},\n  doi={10.1016/j.jeconom.2020.12.001}\n}\n",
                encoding="utf-8",
            )
            (root / "paper" / "sections" / "01_intro.tex").write_text(
                "We follow \\citet{callaway2021} using municipal panel data.\n",
                encoding="utf-8",
            )
            self.assertEqual(main(["check", "--root", str(root)]), 0)

    def test_init_rejects_more_than_two_domains(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            err = io.StringIO()
            with patch("sys.stderr", err):
                code = main(
                    [
                        "init",
                        "--root",
                        tmp,
                        "--domains",
                        "TE",
                        "EM",
                        "DV",
                        "--non-interactive",
                    ]
                )
            self.assertEqual(code, 1)

    def test_check_vetoes_orphan_marker_and_cliche(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "paper" / "sections").mkdir(parents=True)
            (root / "paper" / "refs.bib").write_text("", encoding="utf-8")
            (root / "paper" / "sections" / "03_method.tex").write_text(
                "Following \\cite{silva2024fake}, it is worth noting our sample.\n"
                "% [HUMAN REWRITE | reason: explain identification]\n"
                "% [REESCRITA HUMANA | motivo: compatibilidade pt-BR]\n",
                encoding="utf-8",
            )
            out = io.StringIO()
            with patch("sys.stdout", out):
                code = main(["check", "--root", str(root)])
            self.assertEqual(code, 1)
            report = out.getvalue()
            self.assertIn("VERDICT: VETO", report)
            self.assertIn("silva2024fake", report)
            self.assertEqual(report.count("[HUMAN_REWRITE]"), 2)
            self.assertIn("it is worth noting", report)

    def test_skills_list_validate_and_doctor(self) -> None:
        out = io.StringIO()
        with patch("sys.stdout", out):
            self.assertEqual(main(["skills", "list", "--root", str(REPO_ROOT)]), 0)
            self.assertEqual(main(["skills", "validate", "--root", str(REPO_ROOT)]), 0)
            self.assertEqual(main(["doctor", "--root", str(REPO_ROOT), "--skip-network"]), 0)
        text = out.getvalue()
        self.assertIn("Domain Skills", text)
        self.assertIn("DOCTOR RESULT: HEALTHY", text)

    def test_search_append_bibtex_deduplicates_doi(self) -> None:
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
            root = Path(tmp)
            with patch("ceteris.cli.search_works", return_value=[fake_work]):
                self.assertEqual(main(["search", "olley pakes", "--root", str(root), "--append", "1"]), 0)
                self.assertEqual(main(["search", "olley pakes", "--root", str(root), "--append", "1"]), 0)
            bib_content = (root / "paper" / "refs.bib").read_text(encoding="utf-8")
            self.assertEqual(bib_content.count("@article{"), 1)
            self.assertIn("10.2307/2171831", bib_content)


if __name__ == "__main__":
    unittest.main()
