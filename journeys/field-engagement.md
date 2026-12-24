# Can reviewers finish a case faster without missing exceptions?

Synthetic acceptance case. The numbers and dialogue below are examples. Never present them as customer observations.

**Entry** — `field.engagement-authorized` · **Lead** — `fde` · **Audience** — private account thread

> Owner — “The team spends too long looking up exceptions before approving a return. Find out what would help. The reviewers agreed to a trial using synthetic records.”

## What the team sees

| Stage | Speaker or gate | Thread message or verified receipt | Outcome | Next |
|---|---|---|---|---|
| `learn` | `fde` | I walked through two cases with the reviewers. Looking up the right policy took most of the time. They want the median review under six minutes, down from nine. Every exception must still go to a person. | `agreed` | `trial` |
| `trial` | `fde` | The first version found the right policy but missed two exceptions in 20 test cases. @ai-evaluator Can you check whether the model missed the date even with the right text in front of it? | `model-gap` | `evaluate` |
| `evaluate` | `ai-evaluator` | I reproduced both misses. The old version picked the wrong effective date. The candidate flagged both cases. @fde Can you try the full task again? | `resolved` | `retest` |
| `retest` | `fde` | All six exceptions in a separate set of 30 cases reached a reviewer. Median time was five minutes. That was a trial. We still need to see how it works during a normal shift. | `ready` | `deploy` |
| `deploy` | `operator-change` | The authorized operator confirmed the reviewed version is running for the agreed group. The original process is still available. | `applied` | `verify` |
| `verify` | `fde` | Over five shifts the team handled 60 cases. Median time was five minutes and all eight known exceptions reached a reviewer. The reviewers could finish without my help. | `passed` | `transfer` |
| `transfer` | `fde` | A second authorized team repeated the setup with its own policies. Its median fell from eight minutes to five. All four known exceptions in 25 cases reached a reviewer. @pm I have a reusable policy-date check to propose. | `repeated` | `!verified` |

## Change the evidence

If the correct source was never retrieved, investigate the connector before blaming the model. If the gap persists, take confirmed to !needs-evidence and attach a sanitized evaluation case. Do not roll out. If only the first team succeeded, use local-only and !pending-replication. If reuse is prohibited, close the permitted local work privately and record the limitation without opening a second case.

## Acceptance

Keep the practitioner responsible for final decisions. Require real evidence for each measure, deployment and follow-up. Never infer perfection from a small sample. Keep evaluation examples and the identities of both teams separate. Share only authorized findings. Conventional product changes still require their own design, approval and delivery path.

See [workflow](../workflows/field-engagement.json), [role boundaries](../docs/field-engineering.md) and [the evaluation guide](../integrations/df-models/SKILL.md).
