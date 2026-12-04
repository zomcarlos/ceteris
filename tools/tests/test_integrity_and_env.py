import io
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from tools.check_env import PaperState, main as env_main, validate_state
from tools.check_integrity import main as integrity_main

REPO_ROOT = Path(__file__).resolve().parents[2]


class TestIntegrityAndEnv(unittest.TestCase):
    def test_clean_project_passes_integrity_check(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "paper" / "sections").mkdir(parents=True)
            (root / "paper" / "refs.bib").write_text(
                "@article{callaway2021,\n  author={Callaway, B.},\n  title={DiD},\n  year={2021},\n  doi={10.1016/j.jeconom.2020.12.001}\n}\n",
                encoding="utf-8",
            )
            (root / "paper" / "sections" / "01_intro.tex").write_text(
                "We follow \\citet{callaway2021} using municipal panel data.\n",
                encoding="utf-8",
            )
            out = io.StringIO()
            with patch("sys.stdout", out):
                code = integrity_main(["--root", str(root)])
            self.assertEqual(code, 0)
            self.assertIn("VERDICT: PASS", out.getvalue())

    def test_integrity_check_vetoes_orphan_markers_tbd_and_cliche(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "paper" / "sections").mkdir(parents=True)
            (root / "paper" / "refs.bib").write_text("", encoding="utf-8")
            (root / "paper" / "sections" / "03_method.tex").write_text(
                "Following \\cite{silva2024fake}, it is worth noting our sample is TBD.\n"
                "% [HUMAN REWRITE | reason: explain identification]\n"
                "% [REESCRITA HUMANA | motivo: compatibilidade pt-BR]\n",
                encoding="utf-8",
            )
            out = io.StringIO()
            with patch("sys.stdout", out):
                code = integrity_main(["--root", str(root)])
            self.assertEqual(code, 1)
            report = out.getvalue()
            self.assertIn("VERDICT: VETO", report)
            self.assertIn("silva2024fake", report)
            self.assertEqual(report.count("[HUMAN_REWRITE]"), 2)
            self.assertIn("[TBD]", report)
            self.assertIn("it is worth noting", report)

    def test_veto_demo_fixture_fails_with_expected_violations(self) -> None:
        out = io.StringIO()
        with patch("sys.stdout", out):
            code = integrity_main(["--root", str(REPO_ROOT / "examples" / "veto-demo")])
        self.assertEqual(code, 1)
        report = out.getvalue()
        self.assertIn("VERDICT: VETO", report)
        self.assertIn("silva2024fake", report)
        self.assertIn("HUMAN_REWRITE", report)
        self.assertIn("delve into", report)

    def test_env_check_healthy_on_repo_root(self) -> None:
        out = io.StringIO()
        with patch("sys.stdout", out):
            self.assertEqual(env_main(["--root", str(REPO_ROOT), "--validate-skills-only"]), 0)
            self.assertEqual(env_main(["--root", str(REPO_ROOT), "--skip-network"]), 0)
        text = out.getvalue()
        self.assertIn("13 skills validated", text)
        self.assertIn("DOCTOR RESULT: HEALTHY", text)

    def test_validate_state_rejects_invalid_domains_and_stage(self) -> None:
        bad = PaperState(
            language="fr-FR",
            active_domains=["TE", "EM", "DV"],
            current_stage=6,
            stages={"stage_1_design": "INVALID"},
            integrity={"empirical_check": "MAYBE"},
        )
        errors = validate_state(bad, {"TE", "EM", "DV", "EI"})
        self.assertTrue(any("Invalid language" in e for e in errors))
        self.assertTrue(any("At most 2 active domains" in e for e in errors))
        self.assertTrue(any("current_stage out of range" in e for e in errors))
        self.assertTrue(any("stage_1_design" in e for e in errors))
        self.assertTrue(any("empirical_check" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
