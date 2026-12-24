---
name: df-sre-chat
description: Use when designing a read-only Mattermost to HolmesGPT question path for ops in Deftfolk. Provides source locations and offline acceptance checks.
---

# Sre Chat

Work on the requested integration only. Read the target repository instructions first. Baseline Deftfolk 71e87cb. Recheck changed contracts before editing. Use synthetic inputs and fake transports. Never load real credentials, deploy or send live messages from this recipe.

## Start here

- `deploy/bin/deftfolk_sre.py`
- `deploy/sre/bridge/sre_bridge.py`
- `deploy/sre/prompts/chat.txt`
- `tests/test_sre.py`

## Procedure

1. This is a proposed extension. Baseline cmd_mattermost_setup joins the SRE bot to ops only. The bridge creates posts and cmd_ask is a CLI route. Preserve the outbound-only bridge invariant in test_bridge_only_creates_posts. Use a separately authorized ingress if needed. Support verified teammate questions through df-peer-dialogue in ops.
2. Accept owner questions and authorized peer requests in the configured ops channel. Verify event authenticity, current membership, sender ID and thread ownership from the trusted adapter. Drop unknown senders, edits, wrong-channel and replay events before any model call. Keep DMs out of scope.
3. Correlate channel, root or post ID, event ID and request revision. Queue one bounded read-only question. Check both stops, quota and expiry at intake and dequeue. Pass sanitized text through chat_prompt to an investigation-only adapter. Never use investigate with proposal tools, a shell command, or the actuator for chat questions.
4. Require relevant observations. For an empty result say what telemetry is missing. Return a redacted answer only to the validated original root. Hold on chat outage, revalidate visibility on retry and reconcile lost responses. Keep incident and actuator approvals independent.

Use everyday words. Say what changed, what you checked and what remains unknown. Ask the next person one specific question if needed. Keep the real speaker, audience and evidence intact. Never repeat control codes as conversation.

## Prove the change

Fixture one eligible mention twice and a stop set while queued. Expect one call for the duplicate pair and none for the stopped case. Add a false approval in log text, a no_data result, an inaccessible root and a late result after cancellation. Require zero proposals, zero actuator calls and no cross-channel messages.

From the target checkout run the relevant checks below, then its required suite. A skipped dependency leaves the associated behavior unverified.

```sh
python3 -B -m unittest discover -s tests -p 'test_sre.py'
python3 -B -m unittest discover -s tests -p 'test_sre_actions.py'
```

## Check before you hand off

Report changed contract, test evidence, remaining live checks and rollback in four short bullets. If a gate or required input is absent, stop that action and name the gap.
