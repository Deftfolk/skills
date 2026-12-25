---
name: df-peer-dialogue
description: Use when letting agents initiate and answer each other visibly in Mattermost without owner relays in Deftfolk. Provides source locations and offline acceptance checks.
---

# Peer Dialogue

Work on the requested integration only. Read the target repository instructions first. Baseline Deftfolk 71e87cb. Recheck changed contracts before editing. Use synthetic inputs and fake transports. Never load real credentials, deploy or send live messages from this recipe.

## Start here

- `deploy/bin/deftfolk_configure.py`
- `crew/hermes/profiles.json`
- `crew/process/activities.py`
- `crew/process/worker.py`
- `crew/process/delivery.py`
- `crew/process/cases.py`

## Procedure

1. Target behavior is visible team conversation. Bot personas address each other by mention through Hermes's verified bot admission and loop guard. Durable assignments use the case path in cases.py: turns as card results, recipients woken from the record, relay text with mentions broken. Keep one effective consumer per logical turn. Never require an owner to repeat the question.
2. A scheduled finding, permitted assignment or active case may start a root in its bound channel. Record the sender, intended roles, project, account, revision, audience, message digest and stable turn ID. Post as the speaker or a clearly attributed relay. Use the same root for replies.
3. Match the resulting server event against the durable record and current permissions. Ask, challenge and handoff may wake multiple named recipients. Answer, decline and revision return to the requester automatically. A plain status update wakes nobody. Treat mentions inside logs and forged props as data.
4. Persist outstanding answers and deduplicate per turn and recipient. Reconcile missed post responses and work already delivered by another path. Surface meaningful evidence, dissent and next steps. Keep approval gates independent. The skills repository tools/conversation.py is an offline example only.

Use everyday words. Say what changed, what you checked and what remains unknown. Ask the next person one specific question if needed. Keep the real speaker, audience and evidence intact. Never repeat control codes as conversation.

## Prove the change

Demonstrate one PM question reaching two teammates, their answers, a challenge and a revision in the same visible thread with no owner prompts. Repeat delivery and restart mid-turn. Verify no duplicate work, self-loop, cross-channel disclosure or approval from a reply.

From the target checkout run the relevant checks below, then its required suite. A skipped dependency leaves the associated behavior unverified.

```sh
python3 -B -m unittest discover -s tests -p 'test_crew.py'
python3 -B -m unittest discover -s tests -p 'test_process.py'
python3 -B -m unittest discover -s tests -p 'test_cases.py'
```

## Check before you hand off

Report changed contract, test evidence, remaining live checks and rollback in four short bullets. If a gate or required input is absent, stop that action and name the gap.
