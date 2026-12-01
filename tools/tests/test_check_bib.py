from pathlib import Path
import tempfile
import unittest

from tools.check_bib import audit_bibliography, extract_citations_from_text, main, parse_bib


class TestCheckBib(unittest.TestCase):
    def test_ignores_commented_citations_and_parses_options(self) -> None:
        tex = (
            "Texto principal \\citet[ver][p.~12]{callaway2021, sun2021}.\n"
            "% \\citep{citacao_comentada_inexistente}\n"
            "Porcentagem 10\\% valida \\citep{wooldridge2010}.\n"
        )
        refs = extract_citations_from_text(tex, "01_intro.tex")
        self.assertEqual([r.key for r in refs], ["callaway2021", "sun2021", "wooldridge2010"])
        self.assertEqual([r.line for r in refs], [1, 1, 3])

    def test_parses_nested_braces_and_checks_identifiers(self) -> None:
        bib = """
        @article{callaway2021,
          author = {Callaway, Brantly and Sant'Anna, Pedro H. C.},
          title = {{Difference-in-Differences} with Multiple Time Periods},
          journal = {Journal of Econometrics},
          year = {2021},
          doi = {10.1016/j.jeconom.2020.12.001}
        }
        @book{sem_doi_2020,
          author = {Autor, X.},
          title = {Livro Incompleto},
          year = {2020}
        }
        """
        entries = parse_bib(bib)
        self.assertTrue(entries["callaway2021"].has_identifier)
        self.assertFalse(entries["sem_doi_2020"].has_identifier)

    def test_audit_pass_and_veto_exit_codes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            sec_dir = root / "sections"
            sec_dir.mkdir()
            tex_file = sec_dir / "01_intro.tex"
            bib_file = root / "refs.bib"

            bib_file.write_text(
                "@article{angrist1996,\n"
                "  author = {Angrist, Joshua D. and Imbens, Guido W. and Rubin, Donald B.},\n"
                "  title = {Identification of Causal Effects Using Instrumental Variables},\n"
                "  year = {1996},\n"
                "  doi = {10.1080/01621459.1996.10476902}\n"
                "}\n",
                encoding="utf-8",
            )

            tex_file.write_text("Conforme \\citet{angrist1996} e \\citep{orfao2099}.\n", encoding="utf-8")
            passed, report = audit_bibliography([tex_file], bib_file)
            self.assertFalse(passed)
            self.assertIn("`VETO`", report)
            self.assertIn("orfao2099", report)
            self.assertEqual(main(["--tex-dir", str(sec_dir), "--bib", str(bib_file)]), 1)

            tex_file.write_text("Conforme \\citet{angrist1996}.\n", encoding="utf-8")
            self.assertEqual(main(["--tex-dir", str(sec_dir), "--bib", str(bib_file)]), 0)


if __name__ == "__main__":
    unittest.main()
