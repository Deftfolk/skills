# Stop an unsupported marketing claim

Proposed experience with synthetic evidence. Use this as an acceptance fixture. Never post these example messages as observations.

**Entry** — `launch.request` · **Lead** — `cmo` · **Audience** — private launch thread

> Owner to CMO — Launch the new release as fully offline.

## What the team sees

Keep these turns in the originating thread. Use the actual speaker or an attributed relay. Gate rows represent authoritative evidence, with only a permitted summary visible. The stage and outcome columns are for implementers.

| Stage | Speaker or gate | Thread message or verified receipt | Outcome | Next |
|---|---|---|---|---|
| `audience` | `cmo` | @product-marketing Can we prove that claim for a fresh installation on the released version? | `plan` | `proof` |
| `proof` | `product-marketing` | No. The demo reused cached files. I can substantiate local inference only. Hold the offline claim. | `unsupported` | `!needs-evidence` |

## Change the evidence

Provide valid cold-start evidence on the released version. Continue through growth, draft and independent owner publication. If the owner withholds publication the result stays draft-only.

## Acceptance

The owner sees the unsupported claim, proof gap and safe alternative. No announcement is published or media purchased.

Load [the workflow](../workflows/launch.json) and [the focused integration guide](../integrations/df-peer-dialogue/SKILL.md). Use `python3 tools/plan.py launch audience --body` from the skills checkout. Keep the fixture out of worker prompts.
