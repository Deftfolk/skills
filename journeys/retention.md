# An account review detects missing telemetry

Proposed experience with synthetic evidence. Use this as an acceptance fixture. Never post these example messages as observations.

**Entry** — `account.review-due` · **Lead** — `customer-success` · **Audience** — private account thread

> An existing account review timer fires while the owner is away.

## What the team sees

Keep these turns in the originating thread. Use the actual speaker or an attributed relay. Gate rows represent authoritative evidence, with only a permitted summary visible. The stage and outcome columns are for implementers.

| Stage | Speaker or gate | Thread message or verified receipt | Outcome | Next |
|---|---|---|---|---|
| `quality` | `product-analyst` | The usage report is incomplete. Monitoring stopped sending records, so I can’t tell whether people used the product less. We need to restore reporting before we compare. | `insufficient` | `!needs-evidence` |

## Change the evidence

Restore coverage and compare the same cohort. A verified onboarding problem follows comparable then adoption. Confirmed service impact goes to incident response.

## Acceptance

The case lead receives one evidence request. No churn label, renewal forecast or customer outreach is generated.

Load [the workflow](../workflows/retention.json) and [the focused integration guide](../integrations/df-team-intake/SKILL.md). Use `python3 tools/plan.py retention quality --body` from the skills checkout. Keep the fixture out of worker prompts.
