# Review a shared sandbox policy change

Proposed experience with synthetic evidence. Use this as an acceptance fixture. Never post these example messages as observations.

**Entry** — `control.review` · **Lead** — `security` · **Audience** — restricted security thread

> A trusted control review flags a proposed mount for two workloads.

## What the team sees

Keep these turns in the originating thread. Use the actual speaker or an attributed relay. Gate rows represent authoritative evidence, with only a permitted summary visible. The stage and outcome columns are for implementers.

| Stage | Speaker or gate | Thread message or verified receipt | Outcome | Next |
|---|---|---|---|---|
| `review` | `security` | @platform Can each workload access only its own credentials? | `infrastructure` | `platform` |
| `platform` | `platform` | I prepared a scoped mount plan and recovery steps. Please check the negative case. | `ready` | `verify` |
| `verify` | `security` | The fixture still exposes the other workload’s path. Block the change until isolation is verified. | `gap` | `!blocked` |

## Change the evidence

With independent negative evidence the final stage can return clear. Policy assessment alone cannot activate the environment.

## Acceptance

Attach redacted checks and one corrective action. No broader permissions or live rollout.

Load [the workflow](../workflows/risk.json) and [the focused integration guide](../integrations/df-openshell/SKILL.md). Use `python3 tools/plan.py risk review --body` from the skills checkout. Keep the fixture out of worker prompts.
