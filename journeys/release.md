# A rollout reaches the right environment

Proposed experience with synthetic evidence. Use this as an acceptance fixture. Never post these example messages as observations.

**Entry** — `change.release-nominated` · **Lead** — `release` · **Audience** — private release thread

> Owner nominates merged candidate B for a staged release.

## What the team sees

Keep these turns in the originating thread. Use the actual speaker or an attributed relay. Gate rows represent authoritative evidence, with only a permitted summary visible. The stage and outcome columns are for implementers.

| Stage | Speaker or gate | Thread message or verified receipt | Outcome | Next |
|---|---|---|---|---|
| `plan` | `platform` | Target supports the migration. Restore point R was tested. @release Check the artifact. | `assessed` | `check` |
| `check` | `release` | Artifact B matches the reviewed source. Canary abort threshold and recovery owner are recorded. | `ready` | `deploy` |
| `deploy` | `operator-change` | Authorized operator deployed B to the nominated environment. Receipt identifies the artifact and target. | `deployed` | `health` |
| `health` | `sre` | Canary error rate stayed within the agreed limit through the observation window. | `stable` | `measure` |
| `measure` | `product-analyst` | The eligible retry cohort shows no duplicates with stable legitimate import counts. | `measured` | `close` |
| `close` | `pm` | Release objective met. The private case still requires its own FDE verification. | `verified` | `!verified` |

## Change the evidence

If errors cross the threshold, emit impact and !route-incident. A missing publication or deployment receipt must never be inferred from a successful build.

## Acceptance

Show the current stage when the owner returns. Return the deployment proof to the field lead through an authorized reference. Do not claim site-level success from aggregate health.

Load [the workflow](../workflows/release.json) and [the focused integration guide](../integrations/df-temporal/SKILL.md). Use `python3 tools/plan.py release plan --body` from the skills checkout. Keep the fixture out of worker prompts.
