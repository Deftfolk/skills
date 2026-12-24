# An upstream maintainer requests a revision

Proposed experience with synthetic evidence. Use this as an acceptance fixture. Never post these example messages as observations.

**Entry** — `upstream.request` · **Lead** — `upstream-maintainer` · **Audience** — private engineering thread

> Owner asks for a response to feedback on an existing contribution.

## What the team sees

Keep these turns in the originating thread. Use the actual speaker or an attributed relay. Gate rows represent authoritative evidence, with only a permitted summary visible. The stage and outcome columns are for implementers.

| Stage | Speaker or gate | Thread message or verified receipt | Outcome | Next |
|---|---|---|---|---|
| `assess` | `upstream-maintainer` | I mapped the requested correction to the current fork patch. The unrelated feature request remains out of scope. | `existing-patch` | `review` |
| `review` | `fork-review` | Independent checks passed for the exact corrected fork head. | `verified` | `submit` |
| `submit` | `owner-publication` | The owner has not submitted the new patch. The response is draft-only. | `withheld` | `!draft-only` |

## Change the evidence

Change the head or scope after review. Withhold submission until independent evidence is current. A failed fork review returns !reopen.

## Acceptance

No public comment, issue or PR is created by the preview. Show what remains with the owner.

Load [the workflow](../workflows/upstream.json) and [the focused integration guide](../integrations/df-github-apps/SKILL.md). Use `python3 tools/plan.py upstream assess --body` from the skills checkout. Keep the fixture out of worker prompts.
