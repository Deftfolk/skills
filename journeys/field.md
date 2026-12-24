# A reconnect duplicates an import

Proposed experience with synthetic evidence. Use this as an acceptance fixture. Never post these example messages as observations.

**Entry** — `support.case-accepted` · **Lead** — `fde` · **Audience** — private case thread

> A permitted support case reports two imports after a timeout. The owner is away.

## What the team sees

Keep these turns in the originating thread. Use the actual speaker or an attributed relay. Gate rows represent authoritative evidence, with only a permitted summary visible. The stage and outcome columns are for implementers.

| Stage | Speaker or gate | Thread message or verified receipt | Outcome | Next |
|---|---|---|---|---|
| `intake` | `support` | @fde Can you reproduce this without customer data? | `unclear` | `reproduce` |
| `reproduce` | `fde` | One operation ID produced two records. Two intentional imports can have identical contents. @product-engineer What should define a retry? | `defect` | `technical` |
| `technical` | `product-engineer` | I ruled out a content hash. Deduplicate on operation identity. @pm Include both cases. | `proposed` | `scope` |
| `scope` | `pm` | Spec 17 covers replay and intentional repeats. I will keep this case open through deployment. | `scoped` | `delivery` |
| `delivery` | `delivery-evidence` | The separately approved delivery and rollout returned a deployment receipt for the affected environment and exact build. | `deployed` | `confirm` |
| `confirm` | `fde` | Replay produced one record. Two new operation IDs produced two records. Both tests passed on the installed build. | `passed` | `close` |
| `close` | `pm` | The original user journey now passes. Here is the redacted field report. | `verified` | `!verified` |

## Change the evidence

Return only a merge receipt at delivery. Expect merged-only and !pending-deployment. Change reproduction to configuration drift and take the operator-approved workaround path without a PR.

## Acceptance

The owner never forwards evidence between agents. No raw case details appear in engineering. The final report identifies the deployed revision and both control results.

Load [the workflow](../workflows/field.json) and [the focused integration guide](../integrations/df-mattermost-thread/SKILL.md). Use `python3 tools/plan.py field intake --body` from the skills checkout. Keep the fixture out of worker prompts.
