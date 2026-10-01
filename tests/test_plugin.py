import hashlib
import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"


class PluginTests(unittest.TestCase):
    def test_manifest(self):
        manifest = json.loads((ROOT / "plugin.json").read_text())
        self.assertEqual(
            manifest["$schema"],
            "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
        )
        self.assertEqual(manifest["name"], "kstack")
        self.assertFalse(list(ROOT.glob("*/plugin.json")))

    def test_skill_contracts(self):
        skill_files = sorted(SKILLS.glob("*/SKILL.md"))
        self.assertEqual(
            [path.parent.name for path in skill_files],
            ["abstraction-design", "cyclomatic-complexity", "kiss", "rust-performance", "yagni"],
        )

        for skill_file in skill_files:
            text = skill_file.read_text()
            self.assertTrue(text.startswith("---\n"), skill_file)
            frontmatter = text.split("---\n", 2)[1]
            name_match = re.search(r"^name: (.+)$", frontmatter, re.MULTILINE)
            description_match = re.search(
                r"^description: (.+)$", frontmatter, re.MULTILINE
            )
            self.assertIsNotNone(name_match, skill_file)
            self.assertIsNotNone(description_match, skill_file)
            self.assertEqual(name_match.group(1), skill_file.parent.name)
            self.assertRegex(name_match.group(1), r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
            self.assertLessEqual(len(name_match.group(1)), 64)
            self.assertLessEqual(len(description_match.group(1)), 1024)

            links = re.findall(r"\((references/[^)]+\.md)\)", text)
            for link in links:
                self.assertTrue((skill_file.parent / link).is_file(), link)

    def test_rust_reference_provenance(self):
        skill = SKILLS / "rust-performance"
        provenance = json.loads((skill / "SOURCE.json").read_text())
        self.assertEqual(
            provenance["upstream"],
            "https://github.com/nnethercote/perf-book",
        )
        self.assertRegex(provenance["revision"], r"^[0-9a-f]{40}$")

        for item in provenance["chapters"] + provenance["supplements"]:
            key = "reference" if "reference" in item else "path"
            data = (skill / item[key]).read_bytes()
            self.assertEqual(item["bytes"], len(data), item[key])
            self.assertEqual(item["sha256"], hashlib.sha256(data).hexdigest())

        for license_name in ("LICENSE-APACHE", "LICENSE-MIT", "NOTICE.md"):
            self.assertTrue((skill / license_name).is_file())


if __name__ == "__main__":
    unittest.main()
