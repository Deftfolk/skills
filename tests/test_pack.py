"""Offline structural checks and scenario traces. No worker calls."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ROLES = json.loads((ROOT / "personas.json").read_text())
FLOWS = {p.stem: json.loads(p.read_text()) for p in (ROOT / "workflows").glob("*.json")}
GATES = {"owner-design", "owner-implementation", "repair-authorization", "owner-merge",
         "operator-change", "owner-publication", "delivery-evidence", "fork-review",
         "owner-priority", "owner-commercial", "accepted-scope", "qualified-review"}


def trace(flow, events):
    spec = FLOWS[flow]
    state = spec["start"]
    for event in events.split():
        state = spec["stages"][state]["on"][event]
    return state


class Pack(unittest.TestCase):
    def test_catalog(self):
        files = set()
        names = set()
        for role, record in ROLES.items():
            self.assertTrue(record["skills"])
            for name in record["skills"]:
                self.assertNotIn(name, names)
                names.add(name)
                path = ROOT / "skills" / role / name / "SKILL.md"
                files.add(path)
                text = path.read_text(encoding="utf-8")
                match = re.match(r"^---\nname: ([a-z0-9-]{1,64})\ndescription: ([^\n]{1,1024})\n---\n", text)
                self.assertIsNotNone(match, name)
                self.assertEqual(match[1], name)
                self.assertNotIn(": ", match[2])
                self.assertIn(". Use when ", match[2])
                self.assertEqual(re.findall("^## (.+)$", text, re.M),
                                 ["Inputs", "Procedure", "Result", "Stop conditions",
                                  "Check before you hand off"])
                self.assertIn(f"(skills/{role}/{name}/SKILL.md)", (ROOT / "README.md").read_text())
        self.assertEqual(files, set((ROOT / "skills").rglob("SKILL.md")))

    def test_routes(self):
        used = set()
        gates = set()
        for flow in FLOWS.values():
            self.assertIn(flow["lead"], ROLES)
            stages = flow["stages"]
            seen = set()

            def walk(key, path):
                if key.startswith("!"):
                    self.assertRegex(key, r"^![a-z-]+$")
                    return
                self.assertNotIn(key, path)
                seen.add(key)
                node = stages[key]
                self.assertTrue(node["requires"] and node["on"])
                if "gate" in node:
                    self.assertNotIn("skill", node)
                    gates.add(node["gate"])
                else:
                    self.assertIn(node["skill"], ROLES[node["persona"]]["skills"])
                    used.add(node["skill"])
                for target in node["on"].values():
                    walk(target, path + [key])

            walk(flow["start"], [])
            self.assertEqual(seen, set(stages))
        self.assertEqual(gates, GATES)
        self.assertEqual(used, {s for r in ROLES.values() for s in r["skills"]})

    def test_outcomes(self):
        cases = [
            ("field", "unclear drift applied passed verified", "!verified"),
            ("field", "unclear defect proposed scoped merged-only", "!pending-deployment"),
            ("field", "unclear defect proposed scoped deployed failed", "!reopen"),
            ("field", "documented passed insufficient", "!pending-observation"),
            ("field", "incident", "!route-incident"),
            ("discovery", "external answered decline", "!declined"),
            ("discovery", "technical structural assessed accepted scoped", "!awaiting-implementation-approval"),
            ("delivery", "revoked", "!cancelled"),
            ("delivery", "valid candidate passed unavailable", "!pending-review"),
            ("delivery", "valid candidate passed incomplete", "!pending-evidence"),
            ("delivery", "valid candidate passed accepted stale", "!reopen"),
            ("delivery", "valid candidate failed valid candidate passed accepted merged", "!merged"),
            ("delivery", "valid candidate passed changes exhausted", "!escalate"),
            ("risk", "infrastructure ready gap", "!blocked"),
            ("incident", "mitigation denied", "!escalate"),
            ("release", "assessed ready deployed impact", "!route-incident"),
            ("communications", "guide drafted withheld", "!draft-only"),
            ("upstream", "suitable scoped verified published", "!awaiting-maintainers"),
            ("ai-quality", "safe regression", "!reopen"),
            ("follow-up", "clear", "!no-action"),
        ]
        for flow, events, expected in cases:
            with self.subTest(flow=flow, events=events):
                self.assertEqual(trace(flow, events), expected)
        with self.assertRaises(KeyError):
            trace("delivery", "merged")
        with self.assertRaises(KeyError):
            trace("incident", "mitigation chat-approval")


if __name__ == "__main__":
    unittest.main()
