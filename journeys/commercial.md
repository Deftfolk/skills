# Review a nonstandard service guarantee

Proposed experience with synthetic evidence. Use this as an acceptance fixture. Never post these example messages as observations.

**Entry** — `commercial.exception` · **Lead** — `cro` · **Audience** — restricted commercial thread

> Owner requests a review of an exception to standard support terms.

## What the team sees

Keep these turns in the originating thread. Use the actual speaker or an attributed relay. Gate rows represent authoritative evidence, with only a permitted summary visible. The stage and outcome columns are for implementers.

| Stage | Speaker or gate | Thread message or verified receipt | Outcome | Next |
|---|---|---|---|---|
| `fit` | `cro` | The response-time guarantee requires coverage outside current hours. @cfo What is the downside? | `review` | `cost` |
| `cost` | `cfo` | The cost is bounded only with a defined incident cap. I attached the scenarios. | `bounded` | `terms` |
| `terms` | `legal` | The proposed terms also require exporting diagnostic data. @privacy Check the permitted purpose. | `data` | `privacy` |
| `privacy` | `privacy` | Only anonymized diagnostics fit the stated purpose. I recorded the required change. | `reviewed` | `human` |
| `human` | `qualified-review` | Qualified human reviewers clear the revised document, including the data restriction. | `cleared` | `decision` |
| `decision` | `owner-commercial` | Authorized owner records a negotiating position for this exact revision. Nothing has been sent or signed. | `accepted` | `!internal-position-only` |

## Change the evidence

Remove diagnostic consent. Expect gap and !blocked. A changed document invalidates earlier clearance.

## Acceptance

Keep financial and contract details restricted. The external account receives no response from this run.

Load [the workflow](../workflows/commercial.json) and [the focused integration guide](../integrations/df-team-transitions/SKILL.md). Use `python3 tools/plan.py commercial fit --body` from the skills checkout. Keep the fixture out of worker prompts.
