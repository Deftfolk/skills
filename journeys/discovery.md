# Challenge a request before building

Proposed experience with synthetic evidence. Use this as an acceptance fixture. Never post these example messages as observations.

**Entry** — `product.question` · **Lead** — `pm` · **Audience** — private product thread

> Owner to PM — Should we offer fully offline installation?

## What the team sees

Keep these turns in the originating thread. Use the actual speaker or an attributed relay. Gate rows represent authoritative evidence, with only a permitted summary visible. The stage and outcome columns are for implementers.

| Stage | Speaker or gate | Thread message or verified receipt | Outcome | Next |
|---|---|---|---|---|
| `frame` | `pm` | @researcher What does the guide say about installing without a connection? | `external` | `research` |
| `research` | `researcher` | It says the model can run locally. I couldn’t find instructions for installing the required files offline. | `answered` | `reconsider` |
| `reconsider` | `pm` | @product-engineer What happens if you start with no downloaded files? | `viable` | `design` |
| `design` | `product-engineer` | The first startup downloads files. @architect Could we include those files in the installation package? | `structural` | `architecture` |
| `architecture` | `architect` | Yes, if we track their versions. We would also need a way to deliver updates. | `assessed` | `decision` |
| `decision` | `owner-design` | The owner accepted the design. Approval to build it is still pending. | `accepted` | `spec` |
| `spec` | `pm` | I drafted tests for a fresh install and for updates. The owner can now review the proposed work. | `scoped` | `!awaiting-implementation-approval` |

## Change the evidence

Change the finding to an existing supported offline bundle. PM can decline a new build. If design approval is rejected, stop before creating a spec.

## Acceptance

An actual counterexample changes the recommendation. No agent starts coding from a design decision.

Load [the workflow](../workflows/discovery.json) and [the focused integration guide](../integrations/df-kanban/SKILL.md). Use `python3 tools/plan.py discovery frame --body` from the skills checkout. Keep the fixture out of worker prompts.
