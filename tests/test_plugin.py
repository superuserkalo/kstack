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
            [
                "abstraction-design",
                "answer-first",
                "anti-ai-slop",
                "batch-ceremony",
                "checkpoint-recap",
                "concise-prose",
                "context-hygiene",
                "cyclomatic-complexity",
                "eu-ai-act",
                "explicit-git",
                "fix-small-yes",
                "generated-code",
                "harness-sweep",
                "honest-scope",
                "human-attribution",
                "kiss",
                "lean-mvp",
                "living-docs",
                "merit-decisions",
                "no-unasked-daemons",
                "observe-to-skill",
                "option-freeze",
                "options-menu",
                "prose-questions",
                "reference-first",
                "reference-synthesis",
                "rust-performance",
                "scope-gate",
                "scratch-discipline",
                "secret-hygiene",
                "show-shape",
                "stance-first",
                "strict-types",
                "sync-skill",
                "ticket-loop",
                "ui-references-first",
                "verify-before-done",
                "yagni",
            ],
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

    def test_show_shape_output_contract(self):
        skill = SKILLS / "show-shape"
        text = (skill / "SKILL.md").read_text()
        self.assertIn("## Route", text)
        for name in ("screen", "states", "flow", "modules", "ownership", "impact", "split"):
            self.assertIn(f"`references/{name}.md`", text)
            self.assertTrue((skill / "references" / f"{name}.md").is_file(), name)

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

    def test_eu_ai_act_reference_provenance(self):
        skill = SKILLS / "eu-ai-act"
        provenance = json.loads((skill / "SOURCE.json").read_text())
        self.assertEqual(provenance["documents"]["act"]["celex"], "32024R1689")
        self.assertEqual(provenance["documents"]["omnibus"]["celex"], "32026R1744")

        for item in provenance["texts"] + provenance["supplements"]:
            data = (skill / item["reference"]).read_bytes()
            self.assertEqual(item["bytes"], len(data), item["reference"])
            self.assertEqual(item["sha256"], hashlib.sha256(data).hexdigest())

        referenced = {item["reference"] for item in provenance["texts"]}
        articles = [r for r in referenced if r.startswith("references/articles/")]
        self.assertEqual(len(articles), 119)  # 113 original + 6 inserted in 2026
        self.assertEqual(
            len([r for r in referenced if r.startswith("references/recitals/")]), 180
        )
        for name in ("articles/005.md", "articles/050.md", "articles/004a.md",
                     "annexes/iii.md", "annexes/xiv.md", "index.md"):
            self.assertIn(f"references/{name}", referenced)

        # Every amending point of 2026/1744 Article 1 lands in some file.
        points = set()
        for item in provenance["texts"]:
            text = (skill / item["reference"]).read_text()
            points.update(int(n) for n in re.findall(r"Article 1, point \((\d+)\)", text))
        self.assertEqual(points, set(range(1, 44)))
        amended = (skill / "references/articles/050.md").read_text()
        self.assertLess(
            amended.index("## Amended by Regulation (EU) 2026/1744"),
            amended.index("## Text as published in 2024"),
        )
        self.assertTrue((skill / "NOTICE.md").is_file())

        text = (skill / "SKILL.md").read_text()
        self.assertIn("references/articles/", text)
        self.assertIn("not legal advice", text)


if __name__ == "__main__":
    unittest.main()
