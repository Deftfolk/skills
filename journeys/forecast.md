# Reconcile the commercial forecast

Proposed experience with synthetic evidence. Use this as an acceptance fixture. Never post these example messages as observations.

**Entry** — `pipeline.review` · **Lead** — `revops` · **Audience** — restricted finance thread

> Owner requests an aggregate forecast review.

## What the team sees

Keep these turns in the originating thread. Use the actual speaker or an attributed relay. Gate rows represent authoritative evidence, with only a permitted summary visible. The stage and outcome columns are for implementers.

| Stage | Speaker or gate | Thread message or verified receipt | Outcome | Next |
|---|---|---|---|---|
| `snapshot` | `revops` | The snapshot contained a renewal counted twice. I excluded the duplicate from this analysis. @cfo Here is the aggregate range. | `reconciled` | `forecast` |
| `forecast` | `cfo` | The downside case assumes later conversion and higher support cost. I kept unsigned opportunities separate from booked revenue. | `estimated` | `!internal-report` |

## Change the evidence

Make account identity ambiguous. Return conflict and !needs-input without merging records.

## Acceptance

Report assumptions, period and currency. No CRM edits, individual details in shared channels or automatic bookings.

Load [the workflow](../workflows/forecast.json) and [the focused integration guide](../integrations/df-team-transitions/SKILL.md). Use `python3 tools/plan.py forecast snapshot --body` from the skills checkout. Keep the fixture out of worker prompts.
