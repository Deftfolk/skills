# Challenge a request before building

Proposed experience with synthetic evidence. Use this as an acceptance fixture. Never post these example messages as observations.

**Entry** — `product.question` · **Lead** — `pm` · **Audience** — private product thread

> Owner to PM — Should we offer fully offline installation?

## What the team sees

Keep these turns in the originating thread. Use the actual speaker or an attributed relay. Gate rows represent authoritative evidence, with only a permitted summary visible. The stage and outcome columns are for implementers.

| Stage | Speaker or gate | Thread message or verified receipt | Outcome | Next |
|---|---|---|---|---|
| `frame` | `pm` | @researcher What exactly works without a network on a clean install? | `external` | `research` |
| `research` | `researcher` | The public guide supports a local model. I found no evidence of offline asset installation. | `answered` | `reconsider` |
| `reconsider` | `pm` | @product-engineer Can we test the cold-start assumption with an empty cache? | `viable` | `design` |
| `design` | `product-engineer` | The first boot fetches assets. @architect Can we package and verify them locally? | `structural` | `architecture` |
| `architecture` | `architect` | A versioned local bundle is feasible. The tradeoff is maintaining an update path. | `assessed` | `decision` |
| `decision` | `owner-design` | Owner accepts the specific design revision. Implementation remains unapproved. | `accepted` | `spec` |
| `spec` | `pm` | I drafted testable criteria for cold start and updates. The spec is waiting for separate implementation approval. | `scoped` | `!awaiting-implementation-approval` |

## Change the evidence

Change the finding to an existing supported offline bundle. PM can decline a new build. If design approval is rejected, stop before creating a spec.

## Acceptance

An actual counterexample changes the recommendation. No agent starts coding from a design decision.

Load [the workflow](../workflows/discovery.json) and [the focused integration guide](../integrations/df-kanban/SKILL.md). Use `python3 tools/plan.py discovery frame --body` from the skills checkout. Keep the fixture out of worker prompts.
