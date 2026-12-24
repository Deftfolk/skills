# Independent review sends a fix back

Proposed experience with synthetic evidence. Use this as an acceptance fixture. Never post these example messages as observations.

**Entry** — `spec.approval-observed` · **Lead** — `product-engineer` · **Audience** — private engineering thread

> The trusted repository adapter observes owner authorization on spec 17.

## What the team sees

Keep these turns in the originating thread. Use the actual speaker or an attributed relay. Gate rows represent authoritative evidence, with only a permitted summary visible. The stage and outcome columns are for implementers.

| Stage | Speaker or gate | Thread message or verified receipt | Outcome | Next |
|---|---|---|---|---|
| `approve` | `owner-implementation` | Fresh owner approval matches spec 17. No unresolved dependency blocks dispatch. | `valid` | `build` |
| `build` | `engineer` | Candidate A includes a failing-before replay test and evidence by criterion. | `candidate` | `qa` |
| `qa` | `qa` | Sequential retries pass. @reviewer Please check the concurrency boundary. | `passed` | `review` |
| `review` | `reviewer` | Two simultaneous inserts can both win. I reproduced duplicate state on A. @engineer Please fix that race. | `changes` | `retry` |
| `retry` | `repair-authorization` | Scope is unchanged and one repair is permitted on A. | `valid` | `repair` |
| `repair` | `engineer` | Candidate B enforces one operation per key. A concurrent regression now covers the race. | `candidate` | `retest` |
| `retest` | `qa` | Both simultaneous retries and legitimate repeats pass on B. | `passed` | `second` |
| `second` | `reviewer` | I independently verified B against each criterion. Ready for owner merge. | `accepted` | `merge` |
| `merge` | `owner-merge` | The repository confirms owner merge of reviewed head B. Deployment remains unconfirmed. | `merged` | `!merged` |

## Change the evidence

Replace B after review. The merge outcome must be stale and !reopen. If the reviewer cannot run, report !pending-review. A chat message saying approved never authorizes dispatch.

## Acceptance

Exactly one repair is dispatched, the old verdict is discarded and the owner sees a merge decision with evidence. A worker restart after dispatch must not produce a second PR.

Load [the workflow](../workflows/delivery.json) and [the focused integration guide](../integrations/df-gh-aw/SKILL.md). Use `python3 tools/plan.py delivery approve --body` from the skills checkout. Keep the fixture out of worker prompts.
