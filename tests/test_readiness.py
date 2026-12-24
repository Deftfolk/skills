"""Regression fixtures for the handoff audit. No external services."""
from dataclasses import replace
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from tools.contract import Scope, Run, Receipt, accept
from tools.conversation import Thread, Turn, Post, receive

ROOT = Path(__file__).resolve().parents[1]


class Readiness(unittest.TestCase):
    def setUp(self):
        self.scope = Scope("project", "request", 1, "private", "root", "digest", "account", "case-a")
        self.thread = Thread(self.scope, "channel", "sales", 2)
        self.ask = Turn(self.scope, "q", "sales", "ask", ("solutions-engineer",))
        self.post = Post("channel", "root", "bot", "post")
        self.peer = dict(verified_binding=True, allowed=True,
                         identities={"sales": "bot", "solutions-engineer": "relay"})
        self.stages = json.loads((ROOT / "workflows/sales.json").read_text())["stages"]
        self.run_state = Run(self.scope, "agreement", 1, 50, 3)
        self.receipt = Receipt(self.scope, "e", "agreement", 1, "gate", "accepted-scope", "confirmed")
        self.checks = dict(now=5, verified_inputs=self.stages["agreement"]["requires"],
                           verified_outcome=True, audience_ok=True, policy_ok=True, stopped=False)

    def test_peer_scope_is_required_even_if_both_sides_match(self):
        for change in [dict(account=None), dict(project=" "), dict(graph_digest=""),
                       dict(revision=0), dict(audience=""), dict(request="")]:
            with self.subTest(change=change):
                scope = replace(self.scope, **change)
                thread = replace(self.thread, scope=scope)
                result = receive(thread, replace(self.ask, scope=scope), self.post, **self.peer)
                self.assertEqual(result[2], ())

    def test_no_question_that_cannot_receive_its_reply(self):
        state = replace(self.thread, remaining=1)
        self.assertEqual(receive(state, self.ask, self.post, **self.peer), (state, "escalate", ()))
        state, _, _ = receive(self.thread, self.ask, self.post, **self.peer)
        answer = Turn(self.scope, "a", "solutions-engineer", "answer", ("sales",), "q")
        reply = replace(self.post, author_id="relay", post_id="reply")
        state, _, wakes = receive(state, answer, reply, **self.peer)
        self.assertEqual((wakes, state.remaining, state.pending), (("sales",), 0, ()))

    def test_peer_checks_require_booleans(self):
        for field in ("verified_binding", "allowed"):
            with self.subTest(field=field):
                result = receive(self.thread, self.ask, self.post, **dict(self.peer, **{field: "false"}))
                self.assertEqual(result[2], ())

    def test_gate_checks_require_booleans(self):
        for change in [dict(verified_outcome="false"), dict(audience_ok="no"),
                       dict(policy_ok=1), dict(stopped=None)]:
            with self.subTest(change=change):
                result = accept(self.run_state, self.receipt, self.stages, **dict(self.checks, **change))
                self.assertEqual(result[0], self.run_state)

    def test_gate_needs_actual_input_references(self):
        empty = {key: "" for key in self.checks["verified_inputs"]}
        for bad in [empty, None]:
            with self.subTest(value=bad):
                result = accept(self.run_state, self.receipt, self.stages, **dict(self.checks, verified_inputs=bad))
                self.assertEqual(result[0], self.run_state)

    def test_invalid_checkout_is_actionable(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = subprocess.run([sys.executable, "-B", str(ROOT / "tools/pick.py"),
                                     "peer-dialogue", "--repo", str(Path(tmp) / "missing")],
                                    capture_output=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, b"")
        self.assertNotIn(b"Traceback", result.stderr)

    def test_persona_only_selection_does_not_claim_source_validation(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = subprocess.run([sys.executable, "-B", str(ROOT / "tools/pick.py"),
                                     "df-scope-change", "--repo", tmp], capture_output=True)
        self.assertEqual(result.returncode, 0)
        self.assertIn(b"no mapped source", result.stderr)
