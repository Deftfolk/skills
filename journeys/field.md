# A reconnect duplicates an import

Proposed experience with synthetic evidence. Use this as an acceptance fixture. Never post these example messages as observations.

**Entry** — `support.case-accepted` · **Lead** — `fde` · **Audience** — private case thread

> A permitted support case reports two imports after a timeout. The owner is away.

## What the team sees

Keep these turns in the originating thread. Use the actual speaker or an attributed relay. Gate rows represent authoritative evidence, with only a permitted summary visible. The stage and outcome columns are for implementers.

| Stage | Speaker or gate | Thread message or verified receipt | Outcome | Next |
|---|---|---|---|---|
| `intake` | `support` | @fde Can you reproduce the duplicate without using customer data? | `unclear` | `reproduce` |
| `reproduce` | `fde` | I got two records for one request. People can also import the same file twice on purpose. @product-engineer How can we tell those apart? | `defect` | `technical` |
| `technical` | `product-engineer` | Comparing file contents would drop a valid import. Let’s check the request ID instead. @pm Can you cover both cases? | `proposed` | `scope` |
| `scope` | `pm` | Spec 17 covers both. I’ll keep the case open until we’ve checked the fix at the site. | `scoped` | `delivery` |
| `delivery` | `delivery-evidence` | The operator confirmed which build is running at the affected site. | `deployed` | `confirm` |
| `confirm` | `fde` | I tried both cases there. A retry saved one record. Two separate imports of the same file saved two. | `passed` | `close` |
| `close` | `pm` | The fix worked at the affected site. Here’s the report with customer details removed. | `verified` | `!verified` |

## Change the evidence

Return only a merge receipt at delivery. Expect merged-only and !pending-deployment. Change reproduction to configuration drift and take the operator-approved workaround path without a PR.

## Acceptance

The owner never forwards evidence between agents. No raw case details appear in engineering. The final report identifies the deployed revision and both control results.

Load [the workflow](../workflows/field.json) and [the focused integration guide](../integrations/df-mattermost-thread/SKILL.md). Use `python3 tools/plan.py field intake --body` from the skills checkout. Keep the fixture out of worker prompts.
