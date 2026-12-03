from pathlib import Path
import re
import unittest

REPO_ROOT = Path(__file__).resolve().parents[2]
SKILLS_DIR = REPO_ROOT / ".agent" / "skills"

EXPECTED_SKILLS = {
    "or-advisor",
    "rv-journals-jel",
    "te-economic-theory",
    "em-econometrics",
    "dv-development-economics",
    "ei-industrial-organization",
    "lt-literature-review",
    "rg-methodological-rigor",
    "dd-data-lineage",
    "mt-math-formalization",
    "cd-econometric-code",
    "vz-tables-figures",
    "ec-scientific-writing",
    "dn-dense-anti-ai-prose",
    "re-referee-2",
    "sb-submission",
    "in-integrity-veto",
}

REQUIRED_SECTIONS = [
    "## Objective",
    "## Required Inputs",
    "## Procedure",
    "## Rules and Constraints",
    "## Output Format",
    "## Completion Criteria",
]


class TestSkillsContract(unittest.TestCase):
    def test_baseline_and_community_skills_follow_contract(self) -> None:
        found_dirs = {p.name for p in SKILLS_DIR.iterdir() if p.is_dir()}
        self.assertTrue(
            EXPECTED_SKILLS.issubset(found_dirs),
            f"Missing baseline skills: {sorted(EXPECTED_SKILLS - found_dirs)}",
        )

        for slug in sorted(found_dirs):
            skill_path = SKILLS_DIR / slug / "SKILL.md"
            self.assertTrue(skill_path.is_file(), f"Missing file: {skill_path}")
            content = skill_path.read_text(encoding="utf-8")

            fm_match = re.match(r"^---\n(.*?)\n---\n", content, flags=re.DOTALL)
            self.assertIsNotNone(fm_match, f"Invalid YAML frontmatter in {slug}")
            assert fm_match is not None
            fm_lines = {}
            for line in fm_match.group(1).splitlines():
                self.assertIn(":", line, f"Invalid YAML line in {slug}: {line}")
                k, v = line.split(":", 1)
                fm_lines[k.strip()] = v.strip().strip('"')

            self.assertEqual(fm_lines.get("name"), slug)
            self.assertTrue(fm_lines.get("description"), f"Empty description in {slug}")
            self.assertIn(fm_lines.get("phase"), {"1", "3", "4", "5", "6", "7", "domain", "gate"})
            self.assertTrue(fm_lines.get("subagent"), f"Missing subagent in {slug}")

            body = content[fm_match.end() :].strip()
            self.assertGreaterEqual(len(body), 250, f"Skill body too short/generic in {slug}")

            for section in REQUIRED_SECTIONS:
                self.assertIn(section, content, f"Missing section '{section}' in {slug}")


if __name__ == "__main__":
    unittest.main()
