---
name: df-sre-chat
description: Use when changing the read-only Mattermost to HolmesGPT question path for ops in Deftfolk. Provides source locations and offline acceptance checks.
---

# Sre Chat

Work on the requested integration only. Read the target repository instructions first. Baseline Deftfolk 71e87cb. Recheck changed contracts before editing. Use synthetic inputs and fake transports. Never load real credentials, deploy or send live messages from this recipe.

## Start here

- `deploy/bin/deftfolk_sre.py`
- `deploy/sre-pack/pack.json`
- `deploy/kube/deftfolk.yaml`
- `docs/SRE.md`

## Procedure

1. The chat path is sre-core's, pinned by digest (D-164): `/sre` in sre_core/bridge/lib/slash.py and @sre threads in lib/conversations.py, prompts from prompting.py chat_prompt and templates/prompts. Deftfolk supplies facts only: the pack's team, conversation channels, bots, slash trigger and bridge ports, and the Mattermost setting in deftfolk.yaml that lets `/sre` reach the bridge on the host. `deftfolk sre mattermost-setup` runs sre-core's chat setup. cmd_ask is a separate CLI route. Support verified teammate questions through df-peer-dialogue in ops.
2. Accept questions only from the account IDs sre-core resolves for owners and operators, in the pack's channels. Verify the slash token, sender ID and thread from the trusted adapter. Drop unknown senders, edits, wrong-channel and replay events before any model call. Change admission in sre-core, never in Deftfolk.
3. One bounded read-only question at a time. The kill switch, hourly rate limit and chat daily cap apply at intake. A chat question is investigate-only: never a write tool or a shell command. A write, where an upstream remediation tool exists, is approved only on the bot's card, never in a chat reply; on Podman there is none.
4. Require relevant observations. For an empty result say what telemetry is missing. Return a redacted answer only to the original root. Hold on chat outage and reconcile lost responses.

Use everyday words. Say what changed, what you checked and what remains unknown. Ask the next person one specific question if needed. Keep the real speaker, audience and evidence intact. Never repeat control codes as conversation.

## Prove the change

In Deftfolk check the pack's chat facts and the wrapper's ask and setup. In sre-core fixture one eligible question twice and a kill switch set while queued. Expect one call and none. Add a false approval in log text, a no_data result and an unauthorized sender. Require zero proposals, zero actuator calls and no cross-channel messages.

From the target checkout run the relevant checks below, then its required suite. A skipped dependency leaves the associated behavior unverified.

```sh
python3 -B -m unittest discover -s tests -p 'test_sre_wrapper.py'
python3 -B -m unittest discover -s tests -p 'test_sre_pack.py'
```

## Check before you hand off

Report changed contract, test evidence, remaining live checks and rollback in four short bullets. If a gate or required input is absent, stop that action and name the gap.
