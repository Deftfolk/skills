import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class FieldEngagement(unittest.TestCase):
    def test_changed_evidence(self):
        graph = json.loads((ROOT / "workflows/field-engagement.json").read_text())
        for events, expected in [
            ("unclear", "!needs-input"),
            ("agreed model-gap confirmed", "!needs-evidence"),
            ("agreed model-gap resolved unsafe", "!blocked"),
            ("agreed product-gap", "!route-discovery"),
            ("agreed ready denied", "!deferred"),
            ("agreed ready applied missing", "!pending-observation"),
            ("agreed ready applied failed", "!reopen"),
            ("agreed ready applied passed local-only", "!pending-replication"),
            ("agreed ready applied passed repeated", "!verified"),
        ]:
            with self.subTest(path=events):
                stage = graph["start"]
                for event in events.split():
                    stage = graph["stages"][stage]["on"][event]
                self.assertEqual(stage, expected)
        self.assertEqual(graph["stages"]["evaluate"]["persona"], "ai-evaluator")
        self.assertEqual(graph["stages"]["deploy"]["gate"], "operator-change")

    def test_chat_examples_keep_control_words_separate(self):
        for journey in (ROOT / "journeys").glob("*.md"):
            for line in journey.read_text().splitlines():
                if line.startswith("| `"):
                    message = line.split("|")[3]
                    self.assertNotRegex(message, r"![a-z-]+|\bdf-[a-z-]+|kanban_complete|workflow\.patched")
        for skill in (ROOT / "skills").glob("*/*/SKILL.md"):
            self.assertIn("When speaking in chat", skill.read_text(), str(skill))
