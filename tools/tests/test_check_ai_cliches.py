import json
from pathlib import Path
import tempfile
import unittest

from tools.check_ai_cliches import load_dictionary, main, scan_text


class TestCheckAiCliches(unittest.TestCase):
    def test_detects_pt_and_en_cliches_and_ignores_latex_comments(self) -> None:
        tex = (
            "\\section{Introducao}\n"
            "Vale ressaltar que o crédito rural cresceu no período.\n"
            "% [REESCRITA HUMANA | motivo: remover vale ressaltar que e delve into]\n"
            "This paper aims to delve into regional disparities.\n"
            "Estimamos elasticidade-preço de -0,34 (erro-padrão de 0,08).\n"
        )
        matches = scan_text(tex, "01_intro.tex")
        self.assertEqual(len(matches), 2)
        self.assertEqual(matches[0].line, 2)
        self.assertEqual(matches[0].language, "pt-BR")
        self.assertEqual(matches[1].line, 4)
        self.assertEqual(matches[1].language, "en-US")

    def test_custom_config_and_cli_exit_code(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            cfg = root / "custom.json"
            cfg.write_text(json.dumps({"pt-BR": ["expressao proibida customizada"]}), encoding="utf-8")
            tex_ok = root / "clean.tex"
            tex_bad = root / "bad.tex"
            tex_ok.write_text("O coeficiente estimado é estatisticamente significativo.\n", encoding="utf-8")
            tex_bad.write_text("Usa uma expressao proibida customizada no texto.\n", encoding="utf-8")

            merged = load_dictionary(cfg, merge_defaults=True)
            self.assertIn("expressao proibida customizada", merged["pt-BR"])
            self.assertIn("vale ressaltar que", merged["pt-BR"])

            self.assertEqual(main([str(tex_ok), "--config", str(cfg)]), 0)
            self.assertEqual(main([str(tex_bad), "--config", str(cfg)]), 1)


if __name__ == "__main__":
    unittest.main()
