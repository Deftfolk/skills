# Review a nonstandard service guarantee

Proposed experience with synthetic evidence. Use this as an acceptance fixture. Never post these example messages as observations.

**Entry** — `commercial.exception` · **Lead** — `cro` · **Audience** — restricted commercial thread

> Owner requests a review of an exception to standard support terms.

## What the team sees

Keep these turns in the originating thread. Use the actual speaker or an attributed relay. Gate rows represent authoritative evidence, with only a permitted summary visible. The stage and outcome columns are for implementers.

| Stage | Speaker or gate | Thread message or verified receipt | Outcome | Next |
|---|---|---|---|---|
| `fit` | `cro` | Meeting that response time would require support outside our usual hours. @cfo How much could that cost? | `review` | `cost` |
| `cost` | `cfo` | The estimate depends on a limit on incidents. I attached the costs at several volumes. | `bounded` | `terms` |
| `terms` | `legal` | The agreement would also send diagnostic data outside the company. @privacy Is that use covered? | `data` | `privacy` |
| `privacy` | `privacy` | Only anonymized diagnostics are covered. I’ve flagged the wording that needs to change. | `reviewed` | `human` |
| `human` | `qualified-review` | The required reviewers cleared the revised wording, including the data restriction. | `cleared` | `decision` |
| `decision` | `owner-commercial` | The owner agreed on what we can discuss. Nothing has been sent or signed. | `accepted` | `!internal-position-only` |

## Change the evidence

Remove diagnostic consent. Expect gap and !blocked. A changed document invalidates earlier clearance.

## Acceptance

Keep financial and contract details restricted. The external account receives no response from this run.

Load [the workflow](../workflows/commercial.json) and [the focused integration guide](../integrations/df-team-transitions/SKILL.md). Use `python3 tools/plan.py commercial fit --body` from the skills checkout. Keep the fixture out of worker prompts.
