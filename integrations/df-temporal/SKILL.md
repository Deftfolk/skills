---
name: df-temporal
description: Use when changing Temporal workflow history, retry semantics or durable handoffs in Deftfolk. Provides source locations and offline acceptance checks.
---

# Temporal

Work on the requested integration only. Read the target repository instructions first. Baseline Deftfolk 71e87cb. Recheck changed contracts before editing. Use synthetic inputs and fake transports. Never load real credentials, deploy or send live messages from this recipe.

## Start here

- `crew/process/delivery.py`
- `crew/process/activities.py`
- `crew/process/rules.py`
- `crew/process/worker.py`
- `tests/record_histories.py`

## Procedure

1. Locate the owning workflow in delivery.py. Office scans, Request tracks owner work, Draft follows the outbox, Delivery drives engineering, Supervisor watches stalls, Reminder handles nudges and Contribution follows upstream. Keep external I/O in activities and pure choices in rules.
2. Before changing workflow commands capture histories from the previous release using tests/record_histories.py with the old crew path and a fresh tests/histories subdirectory. Gate incompatible command changes with workflow.patched or apply only to new runs. Preserve continue-as-new state and old inputs.
3. Carry stable request and attempt correlation. Before retried effects check prior receipts, stop state, fresh authorization and budgets. Do not replay external calls inside workflow logic. Never assume durable scheduling gives exactly-once delivery.
4. Preserve registration in worker.py. Test restart between effect and receipt, a superseded request, and a failed downstream read. Keep uncertain reads distinct from absent work.

D-151 records Situation changes on the Deliver card, capped at 48 per UTC day. Keep the d151-situation-on-the-card replay guard. Repeated failures should not spam the board. Test that closing the issue archives the tracking card and ends the workflow.

## Prove the change

Require time-skipping and Replay tests against earlier histories. If the SDK or test server is unavailable, report this gap and withhold compatibility claims. Verify no duplicate child workflow or notice across rollover.

From the target checkout run the relevant checks below, then its required suite. A skipped dependency leaves the associated behavior unverified.

```sh
python3 -B -m unittest discover -s tests -p 'test_process.py'
```

## Check before you hand off

Report changed contract, test evidence, remaining live checks and rollback in four short bullets. If a gate or required input is absent, stop that action and name the gap.
