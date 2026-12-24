# Review a shared sandbox policy change

Proposed experience with synthetic evidence. Use this as an acceptance fixture. Never post these example messages as observations.

**Entry** — `control.review` · **Lead** — `security` · **Audience** — restricted security thread

> A trusted control review flags a proposed mount for two workloads.

## What the team sees

Keep these turns in the originating thread. Use the actual speaker or an attributed relay. Gate rows represent authoritative evidence, with only a permitted summary visible. The stage and outcome columns are for implementers.

| Stage | Speaker or gate | Thread message or verified receipt | Outcome | Next |
|---|---|---|---|---|
| `review` | `security` | @platform Can each service read only its own credentials? | `infrastructure` | `platform` |
| `platform` | `platform` | I’ve drafted a plan to separate the files. Could you check whether either service can still see the other’s files? | `ready` | `verify` |
| `verify` | `security` | One service can still see the other’s folder in the test. Hold the change until we confirm they’re isolated. | `gap` | `!blocked` |

## Change the evidence

With independent negative evidence the final stage can return clear. Policy assessment alone cannot activate the environment.

## Acceptance

Attach redacted checks and one corrective action. No broader permissions or live rollout.

Load [the workflow](../workflows/risk.json) and [the focused integration guide](../integrations/df-openshell/SKILL.md). Use `python3 tools/plan.py risk review --body` from the skills checkout. Keep the fixture out of worker prompts.
