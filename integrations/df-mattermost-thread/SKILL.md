---
name: df-mattermost-thread
description: Use when carrying a Mattermost request through asynchronous replies, retries or handoffs in Deftfolk. Provides source locations and offline acceptance checks.
---

# Mattermost Thread

Work on the requested integration only. Read the target repository instructions first. Baseline Deftfolk 71e87cb. Recheck changed contracts before editing. Use synthetic inputs and fake transports. Never load real credentials, deploy or send live messages from this recipe.

## Start here

- `crew/process/activities.py`
- `crew/process/cases.py`
- `crew/process/worker.py`
- `crew/process/posts.py`
- `deploy/sre/bridge/sre_bridge.py`

## Procedure

1. Identify the sender before editing. Hermes handles direct replies. Temporal tell_owner and tell_crew use configured channels. Mattermost.post in activities stays unthreaded. Mattermost.reply posts in one thread after thread_root checks the root, and returns the post ID. SRE post already accepts a root_id and returns the post ID. Keep those paths distinct.
2. For a new threaded path capture authorized project, channel, request revision and root_id or initial post id at ingress. Persist across the handoff, recheck audience before posting and leave legacy notifications unchanged. If a private root is missing or access changes, hold the result. No broader fallback.
3. Use POST /api/v4/posts with channel_id, message and root_id for a reply. Keep a stable event key bound to the destination and revision. Extend the existing scheduled-time lookup, author and props checks for that destination. Reconcile a lost response before retry. A pending_post_id alone is insufficient.
4. Deliver authorized peer questions and replies through df-peer-dialogue. Bind each to a verified turn, preserve attribution and deduplicate per recipient. A workflow input or command change also needs the Temporal compatibility review.

Check the rendered text after escaping and shortening. At this baseline posts.field folds whitespace and cuts by character count. Ordinary fields get 40 characters and selected reasons get 120. Keep uncertainty and required actions visible even if the last word is cut.

Use everyday words. Say what changed, what you checked and what remains unknown. Ask the next person one specific question if needed. Keep the real speaker, audience and evidence intact. Never repeat control codes as conversation.

## Prove the change

Extend FakeMattermost and IdempotentPosts with two simultaneous roots, a lost response, a forged matching post from a different author, deleted root and legacy unthreaded notification. Verify no DM text crosses channels.

From the target checkout run the relevant checks below, then its required suite. A skipped dependency leaves the associated behavior unverified.

```sh
python3 -B -m unittest discover -s tests -p 'test_process.py'
python3 -B -m unittest discover -s tests -p 'test_sre.py'
```

## Check before you hand off

Report changed contract, test evidence, remaining live checks and rollback in four short bullets. If a gate or required input is absent, stop that action and name the gap.
