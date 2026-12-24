# A new initiative displaces planned work

Proposed experience with synthetic evidence. Use this as an acceptance fixture. Never post these example messages as observations.

**Entry** — `priority.conflict` · **Lead** — `cpo` · **Audience** — private leadership thread

> Owner asks whether offline deployment should displace reliability work.

## What the team sees

Keep these turns in the originating thread. Use the actual speaker or an attributed relay. Gate rows represent authoritative evidence, with only a permitted summary visible. The stage and outcome columns are for implementers.

| Stage | Speaker or gate | Thread message or verified receipt | Outcome | Next |
|---|---|---|---|---|
| `prioritize` | `cpo` | @cto Can we try this without delaying the recovery tests? | `structural` | `tech` |
| `tech` | `cto` | We can build a small prototype with sample data. We’d need someone to maintain updates before a rollout. @engineering-manager Do we have time for both? | `viable` | `capacity` |
| `capacity` | `engineering-manager` | Both need the same reviewer this month. I recommend keeping the recovery tests on schedule. Should we move the prototype to next month? | `conflict` | `!needs-owner` |

## Change the evidence

If capacity fits, require the financial scenario and owner priority receipt. Technical feasibility alone never moves the roadmap.

## Acceptance

The owner gets alternatives and displaced work. Nothing is rescheduled autonomously outside the approved scope.

Load [the workflow](../workflows/strategy.json) and [the focused integration guide](../integrations/df-team-transitions/SKILL.md). Use `python3 tools/plan.py strategy prioritize --body` from the skills checkout. Keep the fixture out of worker prompts.
