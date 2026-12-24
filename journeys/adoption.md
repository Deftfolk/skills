# Verify first value after onboarding

Proposed experience with synthetic evidence. Use this as an acceptance fixture. Never post these example messages as observations.

**Entry** — `account.transfer-confirmed` · **Lead** — `customer-success` · **Audience** — private account thread

> A confirmed account transfer arrives with agreed success criteria.

## What the team sees

Keep these turns in the originating thread. Use the actual speaker or an attributed relay. Gate rows represent authoritative evidence, with only a permitted summary visible. The stage and outcome columns are for implementers.

| Stage | Speaker or gate | Thread message or verified receipt | Outcome | Next |
|---|---|---|---|---|
| `plan` | `customer-success` | Installation finished, but the first import failed. @fde Check the environment. | `field` | `diagnose` |
| `diagnose` | `fde` | I reproduced an incorrect proxy setting. The product version works under the supported configuration. | `drift` | `operator` |
| `operator` | `operator-change` | An authorized operator applied the scoped setting and recorded the prior value. | `applied` | `confirm` |
| `confirm` | `fde` | A new import and its retry now produce one result in the target environment. | `passed` | `verify` |
| `verify` | `customer-success` | The user completed the task independently. First value is verified. | `achieved` | `!verified` |

## Change the evidence

If the correction is declined, stop at !deferred. If only lab evidence exists, keep the field stage pending.

## Acceptance

No code change is needed. Preserve confirmation separately from installation status.

Load [the workflow](../workflows/adoption.json) and [the focused integration guide](../integrations/df-team-transitions/SKILL.md). Use `python3 tools/plan.py adoption plan --body` from the skills checkout. Keep the fixture out of worker prompts.
