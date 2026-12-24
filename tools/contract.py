"""Pure offline reference for host implementers. No authentication or execution.

Trusted inputs must be supplied by an adapter, never by a model or a chat body.
Pin the stage map in durable workflow inputs. Do not do filesystem I/O on replay.
"""
from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Scope:
    project: str
    request: str
    revision: int
    audience: str
    root: str
    graph_digest: str
    purpose: str
    account: str | None = None


@dataclass(frozen=True)
class Run:
    scope: Scope
    stage: str
    attempt: int
    deadline: int
    turns: int
    status: str = "active"
    consumed: tuple = ()


@dataclass(frozen=True)
class Receipt:
    scope: Scope
    event: str
    stage: str
    attempt: int
    source: str
    actor: str
    outcome: str


def accept(run, receipt, stages, *, now, verified_inputs, verified_outcome,
           audience_ok, stopped, policy_ok):
    """Preview one evidence-backed transition. Return unchanged state on refusal."""
    scope = run.scope
    if not all((scope.project, scope.request, scope.audience, scope.root, scope.graph_digest, scope.purpose)):
        return run, "missing-binding"
    if scope.revision < 1 or run.attempt < 1:
        return run, "missing-binding"
    if receipt.scope != run.scope:
        return run, "scope-mismatch"
    if not receipt.event:
        return run, "missing-event"
    if receipt.event in run.consumed:
        return run, "duplicate"
    if run.status != "active" or stopped:
        return run, "inactive"
    if now >= run.deadline or run.turns <= 0:
        return run, "escalate"
    if receipt.stage != run.stage or receipt.attempt != run.attempt:
        return run, "stale"
    node = stages[run.stage]
    if scope.purpose == "account" or node.get("gate") == "accepted-scope":
        if not scope.account:
            return run, "missing-account"
    expected = ("gate", node["gate"]) if "gate" in node else ("assignment", node["persona"])
    if (receipt.source, receipt.actor) != expected:
        return run, "wrong-source"
    if not (audience_ok and policy_ok and verified_outcome):
        return run, "unverified"
    if not set(node["requires"]).issubset(verified_inputs):
        return run, "missing-input"
    target = node["on"].get(receipt.outcome)
    if target is None:
        return run, "invalid-outcome"
    terminal = target.startswith("!")
    return replace(run, stage=target, attempt=1, turns=run.turns - 1,
                   status="returned" if terminal else "active",
                   consumed=run.consumed + (receipt.event,)), "return" if terminal else "advance"
