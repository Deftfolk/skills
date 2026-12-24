---
name: df-team-intake
description: Use when implementing multi-persona Mattermost intake and safe delegation in Deftfolk. Provides source locations and offline acceptance checks.
---

# Team Intake

Work on the requested integration only. Read the target repository instructions first. Baseline Deftfolk 71e87cb. Recheck changed contracts before editing. Use synthetic inputs and fake transports. Never load real credentials, deploy or send live messages from this recipe.

## Start here

- `deploy/bin/deftfolk_configure.py`
- `crew/hermes/profiles.json`
- `crew/skills/chief-of-staff/conversation/SKILL.md`
- `crew/process/activities.py`
- `crew/process/worker.py`

## Procedure

1. Use one proposed event from the skills pack operations.json. Check the receiving role with tools/plan.py. Separate existing profile names from proposed sales and executive identities. A role in a JSON graph does not imply it has a chat account.
2. Bind an authenticated owner or verified teammate post to installation, project, audience, thread and optional account. Route trusted peer turns via df-peer-dialogue. Reject edits, unauthorized participants and replay before model calls. Resolve a single accountable lead. For multiple mentions require a shared intake reservation before dispatching anyone.
3. For advice answer locally. For delegated work correlate the authorized assignment with one versioned request. Keep the board and existing prefixes authoritative. Reject broader recipient scope. Return a redacted specialist finding through the caller when the specialist has no bot.
4. Support status without inference. Implement pause and cancellation as controls on authorized work, never as a model promise. Recheck audience before delivery and fail closed on lost access. Leave gates with the trusted service.

Chat cannot stop the current crew. Tell the operator to run deftfolk stop on the Mac and use deftfolk resume to restart. Never describe a requested stop as completed without confirmation.

Use everyday words. Say what changed, what you checked and what remains unknown. Ask the next person one specific question if needed. Keep the real speaker, audience and evidence intact. Never repeat control codes as conversation.

## Prove the change

Fake two simultaneous mentions, bot replies, same post redelivery, account switch, revoked access and a private root deletion. Assert one logical request, one wake per addressed peer, no cross-account messages and no implicit approvals. Prove one unsupported role blocks safely.

From the target checkout run the relevant checks below, then its required suite. A skipped dependency leaves the associated behavior unverified.

```sh
python3 -B -m unittest discover -s tests -p 'test_crew.py'
python3 -B -m unittest discover -s tests -p 'test_process.py'
```

## Check before you hand off

Report changed contract, test evidence, remaining live checks and rollback in four short bullets. If a gate or required input is absent, stop that action and name the gap.
