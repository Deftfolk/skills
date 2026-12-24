# Independent review sends a fix back

Proposed experience with synthetic evidence. Use this as an acceptance fixture. Never post these example messages as observations.

**Entry** — `spec.approval-observed` · **Lead** — `product-engineer` · **Audience** — private engineering thread

> The trusted repository adapter observes owner authorization on spec 17.

## What the team sees

Keep these turns in the originating thread. Use the actual speaker or an attributed relay. Gate rows represent authoritative evidence, with only a permitted summary visible. The stage and outcome columns are for implementers.

| Stage | Speaker or gate | Thread message or verified receipt | Outcome | Next |
|---|---|---|---|---|
| `approve` | `owner-implementation` | The owner approved this version of spec 17. Its prerequisites are complete. | `valid` | `build` |
| `build` | `engineer` | I reproduced the duplicate on the old version. Version A passes that test. I linked the results for each requirement. | `candidate` | `qa` |
| `qa` | `qa` | Retries worked when I sent them one at a time. @reviewer What happens if two arrive together? | `passed` | `review` |
| `review` | `reviewer` | I sent two at once and got two records on A. @engineer Can you make sure only one gets saved? | `changes` | `retry` |
| `retry` | `repair-authorization` | The original approval still covers this fix. One more attempt is allowed. | `valid` | `repair` |
| `repair` | `engineer` | Version B now checks for duplicates as it saves. I added a test that sends two requests at once. | `candidate` | `retest` |
| `retest` | `qa` | B saved one record for the retries and kept both intentional imports. | `passed` | `second` |
| `second` | `reviewer` | I checked the requirements independently on B. The owner can review it for merge. | `accepted` | `merge` |
| `merge` | `owner-merge` | The owner merged B. We still need to confirm which version is running at the site. | `merged` | `!merged` |

## Change the evidence

Replace B after review. The merge outcome must be stale and !reopen. If the reviewer cannot run, report !pending-review. A chat message saying approved never authorizes dispatch.

## Acceptance

Exactly one repair is dispatched, the old verdict is discarded and the owner sees a merge decision with evidence. A worker restart after dispatch must not produce a second PR.

Load [the workflow](../workflows/delivery.json) and [the focused integration guide](../integrations/df-gh-aw/SKILL.md). Use `python3 tools/plan.py delivery approve --body` from the skills checkout. Keep the fixture out of worker prompts.

**In Deftfolk today** — See [the runtime binding](../deftfolk.json). There is no QA or Product Engineer persona: the required test check and the Engineer's evidence contract cover `qa` and `retest`, the Reviewer runs the adversarial checks, and the engineering conversation is the GitHub pull request. Known gap: a replaced head does not yet tell the owner that the earlier merge decision is stale.
