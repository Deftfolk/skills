# Turn verified changes into an unsent announcement

Proposed experience with synthetic evidence. Use this as an acceptance fixture. Never post these example messages as observations.

**Entry** — `content.request` · **Lead** — `marketing` · **Audience** — private marketing thread

> Owner asks for release notes for a verified version.

## What the team sees

Keep these turns in the originating thread. Use the actual speaker or an attributed relay. Gate rows represent authoritative evidence, with only a permitted summary visible. The stage and outcome columns are for implementers.

| Stage | Speaker or gate | Thread message or verified receipt | Outcome | Next |
|---|---|---|---|---|
| `route` | `chief-of-staff` | @marketing Please draft release notes using the published version and confirmed changes. | `release` | `announce` |
| `announce` | `marketing` | I’ve drafted the upgrade steps, how to opt out and what still doesn’t work. The draft is ready for review. | `drafted` | `owner` |
| `owner` | `owner-publication` | The owner chose to keep the draft private. Nothing was published. | `withheld` | `!draft-only` |

## Change the evidence

An empty draft result must block publication even if the summary looks complete. A confirmed owner publication must match the audience and content revision.

## Acceptance

Preserve the full Markdown result. A proposed draft PR never counts as external publication.

Load [the workflow](../workflows/communications.json) and [the focused integration guide](../integrations/df-outbox/SKILL.md). Use `python3 tools/plan.py communications route --body` from the skills checkout. Keep the fixture out of worker prompts.
