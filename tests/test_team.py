from dataclasses import replace
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tools import plan
from tools.contract import Run, Scope, Receipt, accept

FLOWS = {f.stem: json.loads(f.read_text()) for f in (ROOT / "workflows").glob("*.json")}


class Team(unittest.TestCase):
    def test_sources_and_roles(self):
        self.assertEqual(plan.NAMES, set(FLOWS))
        for event, (name, source, purpose) in plan.OPS["entry"].items():
            self.assertEqual(plan.entry(event, source, purpose), name)
            for bad in [("bot", purpose), ("owner", "wrong"), ("chat-text", purpose)]:
                with self.assertRaises(ValueError):
                    plan.entry(event, *bad)
        with self.assertRaises(ValueError):
            plan.entry("unregistered", "owner", "product")
        for name, role in plan.ROLES.items():
            op = role["operation"]
            self.assertTrue(all(op[k] for k in ("activate", "deliver", "suppress", "boundary", "mode")))
            if op["mode"].startswith("case-"):
                self.assertEqual(op["boundary"], "account")
            self.assertIn("| " + name + " |", (ROOT / "docs/roles.md").read_text())

    def test_every_edge(self):
        gates, returns = set(), set()
        for name, flow in FLOWS.items():
            self.assertIn(f"(workflows/{name}.json)", (ROOT / "README.md").read_text())
            for key, node in flow["stages"].items():
                current = plan.card(name, key)
                if "gate" in node:
                    gates.add(node["gate"])
                    self.assertTrue(current["proof"])
                    self.assertNotIn("path", current)
                else:
                    self.assertTrue((ROOT / current["path"]).is_file())
                for event, target in node["on"].items():
                    nxt = plan.transition(current, event)
                    if target.startswith("!route-"):
                        returns.add(target)
                        self.assertIn(nxt["suggested_followup"], FLOWS)
                    self.assertEqual(nxt.get("terminal", nxt.get("stage")), target)
        self.assertEqual(gates, set(plan.OPS["gates"]))
        self.assertEqual(returns, set(plan.OPS["returns"]))

    def test_business_examples(self):
        cases = [
            ("sales", "evaluate gap", "!route-discovery"),
            ("sales", "evaluate fit pending", "!awaiting-agreement"),
            ("sales", "standard confirmed ready accepted", "!route-adoption"),
            ("sales", "exception", "!route-commercial"),
            ("commercial", "review bounded data gap", "!blocked"),
            ("commercial", "review bounded reviewed cleared accepted", "!internal-position-only"),
            ("technology", "prepared viable accepted", "!route-discovery"),
            ("strategy", "structural viable conflict", "!needs-owner"),
            ("strategy", "feasible fits bounded rejected", "!declined"),
            ("launch", "plan unsupported", "!needs-evidence"),
            ("launch", "plan supported ready ready withheld", "!draft-only"),
            ("launch", "plan supported ready ready published measured stop", "!recommend-stop"),
            ("adoption", "field drift applied passed achieved", "!verified"),
            ("adoption", "support incident", "!route-incident"),
            ("retention", "insufficient", "!needs-evidence"),
            ("forecast", "conflict", "!needs-input"),
            ("partnership", "explore fit reviewed reviewed rejected", "!declined"),
            ("developer-experience", "friction drafted fail", "!reopen"),
            ("data-use", "reviewed reviewed denied", "!blocked"),
        ]
        for name, events, terminal in cases:
            with self.subTest(flow=name, events=events):
                state = plan.card(name)
                for outcome in events.split():
                    state = plan.transition(state, outcome)
                self.assertEqual(state["terminal"], terminal)

    def test_small_context(self):
        for args, count in [(["sales", "qualify", "--outcome", "evaluate"], 1),
                            (["sales", "agreement"], 0)]:
            text = subprocess.check_output([sys.executable, "-B", str(ROOT / "tools/plan.py"),
                                            *args, "--body"], text=True)
            self.assertEqual(text.count("\nname: df-"), count)
            self.assertNotIn("df-prepare-account-transfer", text)


class Handoff(unittest.TestCase):
    def setUp(self):
        scope = Scope("alpha", "r1", 2, "private", "root", "graph-v1", "account", "account-a")
        self.run_state = Run(scope, "qualify", 1, 100, 5)
        self.receipt = Receipt(scope, "e1", "qualify", 1, "assignment", "sales", "standard")
        self.nodes = FLOWS["sales"]["stages"]
        self.opts = dict(now=50, verified_inputs=self.nodes["qualify"]["requires"],
                         verified_outcome=True, audience_ok=True, stopped=False, policy_ok=True)

    def test_duplicate_and_gate(self):
        state, status = accept(self.run_state, self.receipt, self.nodes, **self.opts)
        self.assertEqual((state.stage, status), ("agreement", "advance"))
        self.assertEqual(accept(state, self.receipt, self.nodes, **self.opts), (state, "duplicate"))
        approval = replace(self.receipt, event="e2", stage="agreement", outcome="confirmed")
        opts = dict(self.opts, verified_inputs=self.nodes["agreement"]["requires"])
        for source in ("bot", "assignment", "chat"):
            self.assertEqual(accept(state, replace(approval, source=source, actor="accepted-scope"),
                                    self.nodes, **opts), (state, "wrong-source"))
        gate = replace(approval, source="gate", actor="accepted-scope")
        self.assertEqual(accept(state, gate, self.nodes, **dict(opts, verified_outcome=False)),
                         (state, "unverified"))
        self.assertEqual(accept(state, gate, self.nodes, **opts)[0].stage, "transfer")

    def test_wrong_binding(self):
        for change in [dict(purpose="market"), dict(graph_digest="other"), dict(account="other"), dict(root="other"), dict(project="other"),
                       dict(revision=3), dict(request="other"), dict(audience="shared")]:
            wrong = replace(self.receipt, scope=replace(self.receipt.scope, **change))
            self.assertEqual(accept(self.run_state, wrong, self.nodes, **self.opts),
                             (self.run_state, "scope-mismatch"))

    def test_missing_identity(self):
        for change in [dict(account=None), dict(project=""), dict(graph_digest=""), dict(revision=0)]:
            scope = replace(self.run_state.scope, **change)
            state = replace(self.run_state, scope=scope)
            proposal = replace(self.receipt, scope=scope)
            self.assertEqual(accept(state, proposal, self.nodes, **self.opts)[0], state)

    def test_no_progress(self):
        for changes in [dict(verified_inputs=[]), dict(verified_outcome=False), dict(now=100),
                        dict(audience_ok=False), dict(policy_ok=False), dict(stopped=True)]:
            self.assertEqual(accept(self.run_state, self.receipt, self.nodes,
                                    **dict(self.opts, **changes))[0], self.run_state)
        for change in [dict(status="paused"), dict(status="cancelled"), dict(turns=0), dict(attempt=2)]:
            state = replace(self.run_state, **change)
            self.assertEqual(accept(state, self.receipt, self.nodes, **self.opts)[0], state)
        for change in [dict(source="bot"), dict(actor="cto"), dict(event=""), dict(outcome="approve")]:
            self.assertEqual(accept(self.run_state, replace(self.receipt, **change),
                                    self.nodes, **self.opts)[0], self.run_state)
