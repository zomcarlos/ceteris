from pathlib import Path
import re
import unittest

REPO_ROOT = Path(__file__).resolve().parents[2]
SKILLS_DIR = REPO_ROOT / ".agent" / "skills"

EXPECTED_SKILLS = {
    "or-orientador",
    "rv-periodicos-jel",
    "te-teoria-economica",
    "em-econometria",
    "dv-desenvolvimento",
    "ei-economia-industrial",
    "lt-literatura",
    "rg-rigor-metodologico",
    "dd-dados-proveniencia",
    "mt-formalizacao-matematica",
    "cd-codigo-econometrico",
    "vz-visualizacao-tabelas",
    "ec-redacao-cientifica",
    "dn-escrita-densa-anti-ia",
    "re-referee-2",
    "sb-submissao",
    "in-integridade-veto",
}

REQUIRED_SECTIONS = [
    "## Objetivo",
    "## Entradas Obrigatórias",
    "## Procedimento",
    "## Regras e Restrições",
    "## Formato de Saída",
    "## Critério de Conclusão",
]


class TestSkillsContract(unittest.TestCase):
    def test_baseline_and_community_skills_follow_rfc_contract(self) -> None:
        found_dirs = {p.name for p in SKILLS_DIR.iterdir() if p.is_dir()}
        self.assertTrue(
            EXPECTED_SKILLS.issubset(found_dirs),
            f"Skills base ausentes: {sorted(EXPECTED_SKILLS - found_dirs)}",
        )

        for slug in sorted(found_dirs):
            skill_path = SKILLS_DIR / slug / "SKILL.md"
            self.assertTrue(skill_path.is_file(), f"Ausente: {skill_path}")
            content = skill_path.read_text(encoding="utf-8")

            fm_match = re.match(r"^---\n(.*?)\n---\n", content, flags=re.DOTALL)
            self.assertIsNotNone(fm_match, f"Frontmatter YAML invalido em {slug}")
            assert fm_match is not None
            fm_lines = {}
            for line in fm_match.group(1).splitlines():
                self.assertIn(":", line, f"Linha YAML invalida em {slug}: {line}")
                k, v = line.split(":", 1)
                fm_lines[k.strip()] = v.strip().strip('"')

            self.assertEqual(fm_lines.get("name"), slug)
            self.assertTrue(fm_lines.get("description"), f"Descricao vazia em {slug}")
            self.assertIn(fm_lines.get("phase"), {"1", "3", "4", "5", "6", "7", "domain", "gate"})
            self.assertTrue(fm_lines.get("subagent"), f"Subagent ausente em {slug}")

            body = content[fm_match.end() :].strip()
            self.assertGreaterEqual(len(body), 250, f"Conteudo curto/generico demais em {slug}")

            for section in REQUIRED_SECTIONS:
                self.assertIn(section, content, f"Secao '{section}' ausente em {slug}")


if __name__ == "__main__":
    unittest.main()
