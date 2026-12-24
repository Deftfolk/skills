"""Check the examples against the actual routing tables. No model or network."""
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
DIR = ROOT / "journeys"
OPS = json.loads((ROOT / "operations.json").read_text())


class Journeys(unittest.TestCase):
    def test_all_documented_paths(self):
        names = {p.stem for p in (ROOT / "workflows").glob("*.json")}
        self.assertEqual(names, {p.stem for p in DIR.glob("*.md")} - {"README", "walkthrough"})
        index = (DIR / "README.md").read_text()
        for name in sorted(names):
            with self.subTest(workflow=name):
                self.assertIn(f"]({name}.md)", index)
                graph = json.loads((ROOT / "workflows" / (name + ".json")).read_text())
                text = (DIR / (name + ".md")).read_text()
                entry, lead = re.search(r"\*\*Entry\*\* — `([^`]+)` · \*\*Lead\*\* — `([^`]+)`", text).groups()
                self.assertEqual(OPS["entry"][entry][0], name)
                self.assertEqual(lead, graph["lead"])
                key = graph["start"]
                for line in text.splitlines():
                    if not line.startswith("| `"):
                        continue
                    stage, actor, message, result, target = [s.strip().strip("`") for s in line.split("|")[1:-1]]
                    self.assertEqual(stage, key)
                    self.assertTrue(message)
                    node = graph["stages"][key]
                    self.assertEqual(actor, node.get("gate", node.get("persona")))
                    key = node["on"][result]
                    self.assertEqual(target, key)
                self.assertTrue(key.startswith("!"))
                self.assertIn("## Change the evidence", text)
                self.assertIn("## Acceptance", text)
                self.assertIn(f"(../workflows/{name}.json)", text)

    def test_links_and_parent_receipts(self):
        for path in DIR.glob("*.md"):
            for link in re.findall(r"\]\(([^)]+)\)", path.read_text()):
                self.assertTrue((DIR / link).is_file(), link)
        field = json.loads((ROOT / "workflows/field.json").read_text())["stages"]
        self.assertEqual(field["delivery"]["on"]["merged-only"], "!pending-deployment")
        self.assertEqual(field["delivery"]["on"]["deployed"], "confirm")
        self.assertEqual(field["confirm"]["on"]["failed"], "!reopen")
        self.assertEqual(field["close"]["on"]["insufficient"], "!pending-observation")
