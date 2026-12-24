# The owner returns after a worker restart

Proposed experience with synthetic evidence. Use this as an acceptance fixture. Never post these example messages as observations.

**Entry** — `request.stalled` · **Lead** — `chief-of-staff` · **Audience** — private owner thread

> A timer reports an overdue request while the owner is away.

## What the team sees

Keep these turns in the originating thread. Use the actual speaker or an attributed relay. Gate rows represent authoritative evidence, with only a permitted summary visible. The stage and outcome columns are for implementers.

| Stage | Speaker or gate | Thread message or verified receipt | Outcome | Next |
|---|---|---|---|---|
| `status` | `chief-of-staff` | The board still says review is pending. I checked GitHub and the latest change passed review. Here’s the pull request for your merge decision. | `decision` | `!needs-owner` |

## Change the evidence

If the receipt shows the merge already happened, return clear and !no-action. If the receipt is ambiguous, reconcile before considering a retry.

## Acceptance

One actionable notice survives restart. A repeated timer does not produce another candidate or another unchanged reminder.

Load [the workflow](../workflows/follow-up.json) and [the focused integration guide](../integrations/df-temporal/SKILL.md). Use `python3 tools/plan.py follow-up status --body` from the skills checkout. Keep the fixture out of worker prompts.
