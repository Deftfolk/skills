# A new telemetry purpose requires review

Proposed experience with synthetic evidence. Use this as an acceptance fixture. Never post these example messages as observations.

**Entry** — `data.purpose-changed` · **Lead** — `privacy` · **Audience** — restricted privacy thread

> A validated change record proposes using support history for analytics.

## What the team sees

Keep these turns in the originating thread. Use the actual speaker or an attributed relay. Gate rows represent authoritative evidence, with only a permitted summary visible. The stage and outcome columns are for implementers.

| Stage | Speaker or gate | Thread message or verified receipt | Outcome | Next |
|---|---|---|---|---|
| `map` | `privacy` | I mapped the authorized purpose and proposed retention period. @security Verify access separation. | `reviewed` | `control` |
| `control` | `security` | The approved aggregate view restricts access. The control evidence applies to revision A. | `reviewed` | `human` |
| `human` | `qualified-review` | The reviewer received revision B with a different retention period. Reopen the assessment. | `changed` | `!reopen` |

## Change the evidence

Remove the permitted purpose. The first stage returns gap and !blocked. Do not send raw transcripts to any model.

## Acceptance

Earlier clearance cannot be reused for the changed document. Keep history limited to opaque references.

Load [the workflow](../workflows/data-use.json) and [the focused integration guide](../integrations/df-team-transitions/SKILL.md). Use `python3 tools/plan.py data-use map --body` from the skills checkout. Keep the fixture out of worker prompts.
