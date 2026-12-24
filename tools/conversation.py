"""Offline reference for a visible thread. No network, secrets, approval or execution.

The adapter supplies authenticated server facts and a previously recorded turn.
Body text, mentions and user-controlled properties are never credentials.
"""
from dataclasses import dataclass, replace

from .contract import Scope, present


@dataclass(frozen=True)
class Thread:
    scope: Scope
    channel: str
    lead: str
    remaining: int
    active: bool = True
    posts: tuple[str, ...] = ()
    turns: tuple[str, ...] = ()
    # (turn ID, requester, responder)
    pending: tuple[tuple[str, str, str], ...] = ()


@dataclass(frozen=True)
class Turn:
    scope: Scope
    key: str
    speaker: str
    kind: str
    targets: tuple[str, ...] = ()
    reply_to: str = ""


@dataclass(frozen=True)
class Post:
    channel: str
    root: str
    author_id: str
    post_id: str
    edited: bool = False


def receive(thread, turn, post, *, identities, verified_binding, allowed):
    """Return updated state, accepted disposition and roles to wake once.

    identities maps approved roles to bot IDs or an authorized relay ID.
    verified_binding covers the exact post, content, sender and recorded intent.
    allowed is the host's fresh membership, stop, budget and scope decision.
    """
    if any(flag is not True for flag in (thread.active, allowed, verified_binding)) or post.edited is not False:
        return thread, "held", ()
    if not thread.scope.valid() or not turn.scope.valid():
        return thread, "missing-binding", ()
    if not all(map(present, (thread.channel, post.author_id, post.post_id, turn.key, turn.speaker))):
        return thread, "invalid", ()
    if turn.scope != thread.scope or (post.channel, post.root) != (thread.channel, thread.scope.root):
        return thread, "wrong-thread", ()
    if post.post_id in thread.posts or turn.key in thread.turns:
        return thread, "duplicate", ()
    if identities.get(turn.speaker) != post.author_id:
        return thread, "wrong-speaker", ()
    targets = turn.targets
    if (len(set(targets)) != len(targets) or turn.speaker in targets
            or any(not identities.get(role) for role in targets)):
        return thread, "invalid-target", ()
    pending = list(thread.pending)
    if turn.kind in {"ask", "challenge", "handoff"}:
        if not targets or turn.reply_to:
            return thread, "invalid", ()
        pending.extend((turn.key, turn.speaker, role) for role in targets)
    elif turn.kind in {"answer", "decline", "revision"}:
        if len(targets) != 1 or (turn.reply_to, targets[0], turn.speaker) not in pending:
            return thread, "unmatched", ()
        pending.remove((turn.reply_to, targets[0], turn.speaker))
    elif turn.kind in {"finding", "summary"}:
        if targets or turn.reply_to:
            return thread, "invalid", ()
    elif turn.kind == "close":
        if turn.speaker != thread.lead or targets or turn.reply_to or pending:
            return thread, "unresolved", ()
    else:
        return thread, "unsupported", ()
    # Each unanswered recipient needs one future wake to return its result.
    if len(targets) + len(pending) > thread.remaining:
        return thread, "escalate", ()
    return replace(thread, remaining=thread.remaining - len(targets),
                   pending=tuple(pending), active=turn.kind != "close",
                   posts=thread.posts + (post.post_id,), turns=thread.turns + (turn.key,)), "visible", targets
