from pathlib import Path
import re
import unittest

REPO_ROOT = Path(__file__).resolve().parents[2]
SKILLS_DIR = REPO_ROOT / ".agents" / "skills"

BASELINE_SKILLS = {
    "ceteris-start",
    "ceteris-recap",
    "ceteris-search",
    "ceteris-check",
    "ceteris-design",
    "ceteris-literature",
    "ceteris-analysis",
    "ceteris-write",
    "ceteris-review",
    "domain-economic-theory",
    "domain-econometrics",
    "domain-development",
    "domain-industrial-org",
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
        self.assertTrue(SKILLS_DIR.is_dir(), f"Missing skills directory: {SKILLS_DIR}")
        found_dirs = {p.name for p in SKILLS_DIR.iterdir() if p.is_dir()}
        self.assertTrue(
            BASELINE_SKILLS.issubset(found_dirs),
            f"Missing baseline skills: {sorted(BASELINE_SKILLS - found_dirs)}",
        )

        domain_codes: set[str] = set()
        for slug in sorted(found_dirs):
            skill_path = SKILLS_DIR / slug / "SKILL.md"
            self.assertTrue(skill_path.is_file(), f"Missing file: {skill_path}")
            content = skill_path.read_text(encoding="utf-8")

            fm_match = re.match(r"^---\n(.*?)\n---\n", content, flags=re.DOTALL)
            self.assertIsNotNone(fm_match, f"Invalid YAML frontmatter in {slug}")
            assert fm_match is not None
            fm_lines = {}
            for line in fm_match.group(1).splitlines():
                if not line.strip():
                    continue
                self.assertIn(":", line, f"Invalid YAML line in {slug}: {line}")
                k, v = line.split(":", 1)
                fm_lines[k.strip()] = v.strip().strip('"').strip("'")

            self.assertEqual(fm_lines.get("name"), slug)
            self.assertTrue(fm_lines.get("description"), f"Empty description in {slug}")
            kind = fm_lines.get("kind")
            self.assertIn(kind, {"utility", "stage", "domain"}, f"Invalid kind in {slug}: {kind}")
            if kind == "stage":
                self.assertIn(fm_lines.get("stage"), {"1", "2", "3", "4", "5"}, f"Invalid stage in {slug}")
            if kind == "domain":
                code = fm_lines.get("code", "")
                self.assertRegex(code, r"^[A-Z]{2}$", f"Invalid domain code in {slug}: {code}")
                self.assertNotIn(code, domain_codes, f"Duplicate domain code {code}")
                domain_codes.add(code)

            body = content[fm_match.end() :].strip()
            self.assertGreaterEqual(len(body), 250, f"Skill body too short/generic in {slug}")

            for section in REQUIRED_SECTIONS:
                self.assertIn(section, content, f"Missing section '{section}' in {slug}")

    def test_cross_ai_entrypoints_exist(self) -> None:
        for rel in ("AGENTS.md", "CLAUDE.md", "GEMINI.md", ".github/copilot-instructions.md"):
            path = REPO_ROOT / rel
            self.assertTrue(path.is_file(), f"Missing cross-AI entrypoint: {rel}")

        claude_skills = REPO_ROOT / ".claude" / "skills"
        self.assertTrue(claude_skills.exists(), "Missing .claude/skills symlink")
        self.assertEqual(claude_skills.resolve(), SKILLS_DIR.resolve())


if __name__ == "__main__":
    unittest.main()
