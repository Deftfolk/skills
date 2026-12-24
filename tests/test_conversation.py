import unittest
from dataclasses import replace
from tools.contract import Scope
from tools.conversation import Thread, Turn, Post, receive


class VisibleTeam(unittest.TestCase):
    def setUp(self):
        self.scope = Scope("project", "request", 1, "private", "root", "graph", "product")
        self.thread = Thread(self.scope, "product-channel", "pm", 8)
        self.ids = {"pm": "pm-bot", "researcher": "research-bot", "cto": "team-relay"}
        self.ask = Turn(self.scope, "q", "pm", "ask", ("researcher", "cto"))
        self.post = Post("product-channel", "root", "pm-bot", "1")
        self.checks = dict(identities=self.ids, verified_binding=True, allowed=True)

    def test_visible_exchange_without_owner_relay(self):
        turns = [
            (self.ask, ("researcher", "cto")),
            (Turn(self.scope, "a", "researcher", "answer", ("pm",), "q"), ("pm",)),
            (Turn(self.scope, "b", "cto", "answer", ("pm",), "q"), ("pm",)),
            (Turn(self.scope, "c", "pm", "challenge", ("cto",)), ("cto",)),
            (Turn(self.scope, "d", "cto", "revision", ("pm",), "c"), ("pm",)),
            (Turn(self.scope, "e", "pm", "close"), ()),
        ]
        state = self.thread
        for i, (turn, expected) in enumerate(turns):
            post = replace(self.post, author_id=self.ids[turn.speaker], post_id=str(i))
            state, reason, wakes = receive(state, turn, post, **self.checks)
            self.assertEqual((reason, wakes), ("visible", expected))
        self.assertFalse(state.active)
        self.assertFalse(state.pending)
        self.assertEqual(len(state.posts), 6)

    def test_echoes_and_wrong_audience(self):
        state, _, _ = receive(self.thread, self.ask, self.post, **self.checks)
        for post in [self.post, replace(self.post, post_id="different")]:
            self.assertEqual(receive(state, self.ask, post, **self.checks)[1:], ("duplicate", ()))
        for change in [dict(author_id="outsider"), dict(root="another"), dict(channel="other"), dict(edited=True)]:
            self.assertEqual(receive(self.thread, self.ask, replace(self.post, **change), **self.checks)[2], ())
        for change in [dict(allowed=False), dict(verified_binding=False)]:
            self.assertEqual(receive(self.thread, self.ask, self.post, **dict(self.checks, **change))[2], ())
        for change in [dict(kind="approve"), dict(targets=("pm",)), dict(targets=("unknown",)),
                       dict(scope=replace(self.scope, revision=2)), dict(kind="answer", targets=("cto",))]:
            self.assertEqual(receive(self.thread, replace(self.ask, **change), self.post, **self.checks)[2], ())

    def test_limits_and_informational_posts(self):
        self.assertEqual(receive(replace(self.thread, remaining=1), self.ask, self.post,
                                 **self.checks)[1:], ("escalate", ()))
        info = replace(self.ask, kind="finding", targets=())
        self.assertEqual(receive(self.thread, info, self.post, **self.checks)[1:], ("visible", ()))
        state = receive(self.thread, self.ask, self.post, **self.checks)[0]
        close = Turn(self.scope, "end", "pm", "close")
        self.assertEqual(receive(state, close, replace(self.post, post_id="2"),
                                 **self.checks)[1:], ("unresolved", ()))
