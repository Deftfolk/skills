# An alert fires while Mattermost is down

Proposed experience with synthetic evidence. Use this as an acceptance fixture. Never post these example messages as observations.

**Entry** — `alert.firing` · **Lead** — `sre` · **Audience** — private ops thread after recovery

> A verified alert reports that the chat service cannot reach its database.

## What the team sees

Keep these turns in the originating thread. Use the actual speaker or an attributed relay. Gate rows represent authoritative evidence, with only a permitted summary visible. The stage and outcome columns are for implementers.

| Stage | Speaker or gate | Thread message or verified receipt | Outcome | Next |
|---|---|---|---|---|
| `triage` | `sre` | Database checks failed just before chat went down. That timing alone doesn’t prove the cause. I’ve recorded a recovery plan and how to undo it. | `mitigation` | `authorize` |
| `authorize` | `operator-change` | The operator confirmed the approved recovery step ran. We still need to check the service. | `applied` | `observe` |
| `observe` | `sre` | Chat and database checks passed throughout the recovery window. @pm Can we test what happens to messages queued during an outage? | `stable` | `prevention` |
| `prevention` | `pm` | I’ll propose a test that checks for missing or repeated messages when chat comes back. | `needed` | `!route-discovery` |

## Change the evidence

While chat is down, record observations independently. If the usual approval surface is unavailable, wait for valid operator evidence. On denial escalate. Missing telemetry cannot prove recovery.

## Acceptance

Reconcile missed notices in order under one incident root when chat returns. Duplicate firing and resolution events create no duplicate work. The incident service remains the only actuator path.

Load [the workflow](../workflows/incident.json) and [the focused integration guide](../integrations/df-alertmanager/SKILL.md). Use `python3 tools/plan.py incident triage --body` from the skills checkout. Keep the fixture out of worker prompts.
