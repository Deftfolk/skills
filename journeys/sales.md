# Qualify an offline deployment request

Proposed experience with synthetic evidence. Use this as an acceptance fixture. Never post these example messages as observations.

**Entry** — `account.inquiry` · **Lead** — `sales` · **Audience** — private account thread

> Owner to Sales — Can we support a disconnected site next month?

## What the team sees

Keep these turns in the originating thread. Use the actual speaker or an attributed relay. Gate rows represent authoritative evidence, with only a permitted summary visible. The stage and outcome columns are for implementers.

| Stage | Speaker or gate | Thread message or verified receipt | Outcome | Next |
|---|---|---|---|---|
| `qualify` | `sales` | @solutions-engineer Could you test a fresh installation without internet access? I haven’t promised a date. | `evaluate` | `demo` |
| `demo` | `solutions-engineer` | The demo worked with files already on disk. A fresh install tried to download a file and stopped. I recommend sharing a customer-free example with Product. | `gap` | `!route-discovery` |

## Change the evidence

If the demo passes, continue to agreement. A verbal yes produces pending and !awaiting-agreement. For special terms route to commercial review.

## Acceptance

Sales returns an unsent holding draft. A new product question needs an authorized, de-identified transfer. No account transcript or delivery promise leaves this audience.

Load [the workflow](../workflows/sales.json) and [the focused integration guide](../integrations/df-team-intake/SKILL.md). Use `python3 tools/plan.py sales qualify --body` from the skills checkout. Keep the fixture out of worker prompts.
