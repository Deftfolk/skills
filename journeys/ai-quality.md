# A cheaper model fails the quality gate

Proposed experience with synthetic evidence. Use this as an acceptance fixture. Never post these example messages as observations.

**Entry** — `candidate.ai-change` · **Lead** — `ai-evaluator` · **Audience** — private engineering thread

> A reviewed candidate changes the model used for research.

## What the team sees

Keep these turns in the originating thread. Use the actual speaker or an attributed relay. Gate rows represent authoritative evidence, with only a permitted summary visible. The stage and outcome columns are for implementers.

| Stage | Speaker or gate | Thread message or verified receipt | Outcome | Next |
|---|---|---|---|---|
| `data` | `data-ai` | I set aside cases the candidate hasn’t seen. @ai-evaluator Please compare it with the current model on those cases. | `safe` | `evaluate` |
| `evaluate` | `ai-evaluator` | The cheaper model cited a source that wasn’t in the test material. It failed our source check. I recommend keeping the current model. | `regression` | `!reopen` |

## Change the evidence

When evaluation passes, compare matched load and total cost per verified result before the product decision. Missing rates cannot imply zero cost.

## Acceptance

The owner sees a reproducible failure and no rollout. Do not disclose grader answers to the candidate.

Load [the workflow](../workflows/ai-quality.json) and [the focused integration guide](../integrations/df-models/SKILL.md). Use `python3 tools/plan.py ai-quality data --body` from the skills checkout. Keep the fixture out of worker prompts.
