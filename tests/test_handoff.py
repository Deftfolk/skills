"""Check that the developer handoff remains reachable from both entry points."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


class Assignment(unittest.TestCase):
    def test_entry_points_and_files(self):
        for filename in ("README.md", "CLAUDE.md", "docs/CLAUDE-CODE.md", "docs/readiness.md"):
            path = ROOT / filename
            text = path.read_text()
            if path.parent == ROOT:
                self.assertIn("(docs/CLAUDE-CODE.md)", text)
                self.assertIn("(docs/readiness.md)", text)
            for link in re.findall(r"\]\(([^)]+)\)", text):
                if not link.startswith(("https:", "#")):
                    self.assertTrue((path.parent / link.split("#")[0]).is_file(), link)
