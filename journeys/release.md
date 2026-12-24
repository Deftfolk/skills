# A rollout reaches the right environment

Proposed experience with synthetic evidence. Use this as an acceptance fixture. Never post these example messages as observations.

**Entry** — `change.release-nominated` · **Lead** — `release` · **Audience** — private release thread

> Owner nominates merged candidate B for a staged release.

## What the team sees

Keep these turns in the originating thread. Use the actual speaker or an attributed relay. Gate rows represent authoritative evidence, with only a permitted summary visible. The stage and outcome columns are for implementers.

| Stage | Speaker or gate | Thread message or verified receipt | Outcome | Next |
|---|---|---|---|---|
| `plan` | `platform` | The target supports this change. We tested the restore point. @release Can you check the build? | `assessed` | `check` |
| `check` | `release` | Build B matches the reviewed code. We’ve recorded when to stop the rollout and who will restore the previous version. | `ready` | `deploy` |
| `deploy` | `operator-change` | The operator confirmed build B is running in the intended environment. | `deployed` | `health` |
| `health` | `sre` | The error rate stayed within the agreed limit for the first group throughout the observation period. | `stable` | `measure` |
| `measure` | `product-analyst` | I found no duplicates among the retries we tracked. The number of intentional imports stayed steady. | `measured` | `close` |
| `close` | `pm` | The rollout met its target. @fde Can you confirm the fix at the affected site? | `verified` | `!verified` |

## Change the evidence

If errors cross the threshold, emit impact and !route-incident. A missing publication or deployment receipt must never be inferred from a successful build.

## Acceptance

Show the current stage when the owner returns. Return the deployment proof to the field lead through an authorized reference. Do not claim site-level success from aggregate health.

Load [the workflow](../workflows/release.json) and [the focused integration guide](../integrations/df-temporal/SKILL.md). Use `python3 tools/plan.py release plan --body` from the skills checkout. Keep the fixture out of worker prompts.

**In Deftfolk today** — See [the runtime binding](../deftfolk.json). Deftfolk deploys nothing (D-141). Release enters at `check`, drafts the release and an announcement from merged pull requests, and stops at `!draft-only` until the owner publishes. `plan`, `deploy`, `health`, `measure` and `close` wait for later.
