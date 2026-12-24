---
name: df-team-transitions
description: Use when mapping a product team playbook to versioned Temporal transitions in Deftfolk. Provides source locations and offline acceptance checks.
---

# Team Transitions

Work on the requested integration only. Read the target repository instructions first. Baseline Deftfolk 16067ce. Recheck changed contracts before editing. Use synthetic inputs and fake transports. Never load real credentials, deploy or send live messages from this recipe.

## Start here

- `crew/process/delivery.py`
- `crew/process/activities.py`
- `crew/process/worker.py`
- `crew/process/rules.py`
- `tests/record_histories.py`

## Procedure

1. Start with one stage preview from the skills pack. Reuse the existing request, draft or delivery path where possible. Keep transient advice local. Do not register a workflow per role or interpret a Markdown instruction as a command.
2. Bind the graph version and digest to a durable request. Resolve references in activities, send only opaque facts to workflow history, and select transitions deterministically. Do not read skills files during replay. Preserve previous histories and existing patch boundaries.
3. Separate waiting for evidence from retrying transport failure. Use bounded timers, verified signals, one current attempt and one assignee. Recheck human and service decisions on the authoritative artifact. Model output cannot satisfy a gate.
4. Treat terminal routes as proposals to the accountable lead. Create a new child only after scope, consent, cycle and budget checks. Keep stable effect keys across retries. Carry pending signals and receipts across continuation.

## Prove the change

Exercise cancellation before dispatch, duplicate and stale completions, loss of approval, wrong account, restart after remote effect and a withheld publication. Test prior histories and native dependency ordering. Keep the pure contract fixture separate from actual authentication.

From the target checkout run the relevant checks below, then its required suite. A skipped dependency leaves the associated behavior unverified.

```sh
python3 -B -m unittest discover -s tests -p 'test_process.py'
python3 -B -m unittest discover -s tests -p 'test_ordering.py'
```

## Check before you hand off

Report changed contract, test evidence, remaining live checks and rollback in four short bullets. If a gate or required input is absent, stop that action and name the gap.
