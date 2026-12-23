import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

class ProjectStructureTests(unittest.TestCase):
    def test_expected_skills_exist(self):
        expected = {
            "is-design-engineer", "sdlc-method-selection", "software-acquisition-reuse",
            "project-selection", "project-planning-management", "requirements-engineering",
            "process-modeling", "conceptual-data-modeling", "logical-physical-database",
            "forms-reports-design", "interface-dialogue-design", "input-validation",
            "usability-human-factors", "distributed-internet-architecture",
            "implementation-testing-deployment", "systems-maintenance", "design-assurance-review"
        }
        found = {p.name for p in (ROOT / ".opencode" / "skills").iterdir() if p.is_dir()}
        self.assertEqual(expected, found)

    def test_every_skill_has_frontmatter_and_body(self):
        for folder in (ROOT / ".opencode" / "skills").iterdir():
            p = folder / "SKILL.md"
            self.assertTrue(p.is_file(), folder.name)
            text = p.read_text(encoding="utf-8")
            self.assertTrue(text.startswith("---\n"), folder.name)
            self.assertIn("\nname: " + folder.name + "\n", text, folder.name)
            self.assertIn('\ndescription: "', text, folder.name)
            self.assertGreater(len(text), 600, folder.name)

    def test_all_fourteen_chapter_guides_exist(self):
        guides = list((ROOT / "references" / "chapter-guides").glob("chapter-*.md"))
        self.assertEqual(14, len(guides))

    def test_dependency_graph_references_real_skills(self):
        graph = json.loads((ROOT / "skill-dependencies.json").read_text(encoding="utf-8"))
        found = {p.name for p in (ROOT / ".opencode" / "skills").iterdir() if p.is_dir()}
        self.assertEqual(found, set(graph))
        for deps in graph.values():
            self.assertTrue(set(deps).issubset(found))

    def test_skill_index_matches_directories(self):
        index = json.loads((ROOT / "skill-index.json").read_text(encoding="utf-8"))
        ids = {item["id"] for item in index["skills"]}
        found = {p.name for p in (ROOT / ".opencode" / "skills").iterdir() if p.is_dir()}
        self.assertEqual(found, ids)

    def test_reference_map_has_all_chapters(self):
        text = (ROOT / "references" / "book-map.md").read_text(encoding="utf-8")
        for n in range(1, 15): self.assertIn(f"| {n} |", text)

    def test_templates_and_examples_exist(self):
        self.assertGreaterEqual(len(list((ROOT / "templates").glob("*.md"))), 12)
        self.assertGreaterEqual(len(list((ROOT / "examples").glob("*.md"))), 2)

    def test_validator_runs(self):
        import subprocess, sys
        result = subprocess.run([sys.executable, str(ROOT / "scripts" / "validate_project.py")], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

if __name__ == "__main__":
    unittest.main()
