"""Check deftfolk.json, the binding of workflow stages to Deftfolk runtime actors. No model, network or runtime checkout."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BINDING = json.loads((ROOT / "deftfolk.json").read_text())
FLOWS = {p.stem: json.loads(p.read_text()) for p in (ROOT / "workflows").glob("*.json")}
ROUTES = json.loads((ROOT / "routes.json").read_text())
MODEL_ACTORS = {"chief-of-staff", "pm", "engineer", "reviewer", "release"}


class Binding(unittest.TestCase):
    def test_same_runtime_baseline_as_the_guides(self):
        self.assertEqual(BINDING["reviewed_against"], ROUTES["baseline"])

    def test_every_stage_is_bound_or_deferred(self):
        for name, bound in BINDING["workflows"].items():
            with self.subTest(workflow=name):
                self.assertIn(name, FLOWS)
                self.assertEqual(set(bound["stages"]), set(FLOWS[name]["stages"]))
                for stage, record in bound["stages"].items():
                    self.assertEqual(("by" in record) + ("later" in record), 1, stage)
                    if "later" in record:
                        self.assertTrue(record["later"].strip(), stage)
                        continue
                    self.assertTrue(record["by"] and set(record["by"]) <= set(BINDING["actors"]), stage)
                    self.assertTrue(record["how"].strip(), stage)
                    for ref in record["source"]:
                        path = ref.split(":", 1)[0]
                        self.assertFalse(path.startswith("/") or ".." in Path(path).parts, ref)

    def test_owner_gates_stay_with_the_owner(self):
        """A gate the graph gives the owner is never fulfilled by a model actor alone."""
        for name, bound in BINDING["workflows"].items():
            for stage, node in FLOWS[name]["stages"].items():
                record = bound["stages"][stage]
                if "by" not in record or "gate" not in node:
                    continue
                with self.subTest(workflow=name, stage=stage):
                    self.assertFalse(set(record["by"]) <= MODEL_ACTORS, "a gate needs the owner or deterministic code")
                    if node["gate"].startswith("owner-"):
                        self.assertIn("owner", record["by"])

    def test_runtime_path_is_connected(self):
        """From the entry, bound stages reach each other; an edge into a deferred stage ends at a declared outcome."""
        for name, bound in BINDING["workflows"].items():
            with self.subTest(workflow=name):
                stages, flow, stops = bound["stages"], FLOWS[name]["stages"], bound.get("stops", {})
                self.assertIn("by", stages[bound["entry"]])
                for stage, outcome in stops.items():
                    self.assertIn("later", stages[stage])
                    self.assertRegex(outcome, r"^![a-z-]+$")
                seen, todo = set(), [bound["entry"]]
                while todo:
                    key = todo.pop()
                    if key in seen:
                        continue
                    seen.add(key)
                    for target in flow[key]["on"].values():
                        if target.startswith("!"):
                            continue
                        if "later" in stages[target]:
                            self.assertIn(target, stops, f"{key} reaches deferred {target} without a declared outcome")
                        else:
                            todo.append(target)
                self.assertEqual(seen, {k for k, v in stages.items() if "by" in v}, "every bound stage is reachable")

    def test_gaps_name_a_stage(self):
        for name, bound in BINDING["workflows"].items():
            for gap in bound["gaps"]:
                stage = re.match(r"^([a-z-]+)(/[a-z-]+)?: ", gap)
                self.assertIsNotNone(stage, gap)
                self.assertIn(stage[1], bound["stages"])

    def test_the_binding_catches_mistakes(self):
        record = BINDING["workflows"]["delivery"]["stages"]["merge"]
        saved = dict(record)
        try:
            record["by"] = ["reviewer"]
            result = unittest.TestResult()
            Binding("test_owner_gates_stay_with_the_owner").run(result)
            self.assertEqual(len(result.failures), 1)
        finally:
            record.clear()
            record.update(saved)


if __name__ == "__main__":
    unittest.main()
