# A new developer gets stuck in setup

Proposed experience with synthetic evidence. Use this as an acceptance fixture. Never post these example messages as observations.

**Entry** — `quickstart.check` · **Lead** — `devrel` · **Audience** — private product thread

> Owner requests a clean-room quickstart check.

## What the team sees

Keep these turns in the originating thread. Use the actual speaker or an attributed relay. Gate rows represent authoritative evidence, with only a permitted summary visible. The stage and outcome columns are for implementers.

| Stage | Speaker or gate | Thread message or verified receipt | Outcome | Next |
|---|---|---|---|---|
| `reproduce` | `devrel` | The first command assumes setup is complete. @technical-writer Can you add the missing step and explain how to recover? | `friction` | `write` |
| `write` | `technical-writer` | I added the setup step and the result you should see. Can you try again from a clean start? | `drafted` | `check` |
| `check` | `devrel` | I followed the revised guide on a clean system and got the expected result. I recorded the version I used. | `pass` | `publish` |
| `publish` | `owner-publication` | The guide is still private while the owner reviews it. | `withheld` | `!draft-only` |

## Change the evidence

Break the prerequisite again. The second check returns fail and !reopen rather than publishing the draft.

## Acceptance

Return the reproducible trace and an unsent guide. Exclude internal credentials and machine-specific paths.

Load [the workflow](../workflows/developer-experience.json) and [the focused integration guide](../integrations/df-persona-import/SKILL.md). Use `python3 tools/plan.py developer-experience reproduce --body` from the skills checkout. Keep the fixture out of worker prompts.
