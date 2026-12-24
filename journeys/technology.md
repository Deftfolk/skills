# Evaluate a shared platform dependency

Proposed experience with synthetic evidence. Use this as an acceptance fixture. Never post these example messages as observations.

**Entry** — `platform.tradeoff` · **Lead** — `cto` · **Audience** — private technical leadership thread

> Owner asks whether to replace the existing model gateway.

## What the team sees

Keep these turns in the originating thread. Use the actual speaker or an attributed relay. Gate rows represent authoritative evidence, with only a permitted summary visible. The stage and outcome columns are for implementers.

| Stage | Speaker or gate | Thread message or verified receipt | Outcome | Next |
|---|---|---|---|---|
| `options` | `architect` | The replacement is easier to set up, but recovery works differently. @cto Can we safely switch back if it fails? | `prepared` | `challenge` |
| `challenge` | `cto` | We haven’t timed recovery yet. I’d test both options under the same outage before making a change. | `experiment` | `!needs-evidence` |

## Change the evidence

When an exit test exists, compare both options under identical failure conditions. A viable design still requires an authoritative design decision.

## Acceptance

Return one falsifiable experiment and threshold. No live endpoint changes.

Load [the workflow](../workflows/technology.json) and [the focused integration guide](../integrations/df-models/SKILL.md). Use `python3 tools/plan.py technology options --body` from the skills checkout. Keep the fixture out of worker prompts.
