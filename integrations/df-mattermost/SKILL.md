---
name: df-mattermost
description: Use when configuring Mattermost bot identities, owner mentions or silent replies in Deftfolk. Provides source locations and offline acceptance checks.
---

# Mattermost

Work on the requested integration only. Read the target repository instructions first. Baseline Deftfolk 71e87cb. Recheck changed contracts before editing. Use synthetic inputs and fake transports. Never load real credentials, deploy or send live messages from this recipe.

## Start here

- `deploy/bin/deftfolk_configure.py`
- `crew/hermes/profiles.json`
- `crew/skills/chief-of-staff/conversation/SKILL.md`

## Procedure

1. Trace configure_mattermost for profile loop, private decisions and crew channels, membership and per-bot token reuse. The separate SRE setup owns ops. Verify an existing username is the expected bot before issuing credentials. Add a refusal test for a human name collision.
2. In configure_hermes inspect the effective environment after profile overrides. Baseline MATTERMOST_ALLOW_BOTS=none filters the human path. Keep owner checks and thread replies. Implement df-peer-dialogue on a distinct authenticated event path so teammates can address each other. Do not enable unrestricted bot broadcasts. Preserve suppression of tool progress and restart noise.
3. For a silent bot check identity, membership, enabled platform, home channel, owner ID and explicit mention in that order. Do not assume DM or unmentioned follow-up support from the flags alone. Route asynchronous results through df-mattermost-thread.

D-150 validates home_channel before applying profiles with tokens. Chief uses decisions. PM, Researcher and Marketing use crew. Missing home channel must fail setup. This does not authorize moving a private reply there.

Use everyday words. Say what changed, what you checked and what remains unknown. Ask the next person one specific question if needed. Keep the real speaker, audience and evidence intact. Never repeat control codes as conversation.

Read delivery status from the newest workflow Situation on its Deliver card and GitHub. If they differ, explain the difference and prefer GitHub. Never infer status from the chat history.

## Prove the change

Capture fake provisioning twice. Expect one distinct credential per profile, no extra issuance on repeat and no credentials in logs. Check owner mention, stranger, bot echo and DM separately. Config assertions alone cannot prove gateway behavior.

From the target checkout run the relevant checks below, then its required suite. A skipped dependency leaves the associated behavior unverified.

```sh
python3 -B -m unittest discover -s tests -p 'test_crew.py'
python3 -B -m unittest discover -s tests -p 'test_jobs.py'
```

## Check before you hand off

Report changed contract, test evidence, remaining live checks and rollback in four short bullets. If a gate or required input is absent, stop that action and name the gap.
