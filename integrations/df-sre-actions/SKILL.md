---
name: df-sre-actions
description: Use when changing guarded SRE proposals, owner reactions or remediation policy in Deftfolk. Provides source locations and offline acceptance checks.
---

# Sre Actions

Work on the requested integration only. Read the target repository instructions first. Baseline Deftfolk 71e87cb. Recheck changed contracts before editing. Use synthetic inputs and fake transports. Never load real credentials, deploy or send live messages from this recipe.

## Start here

- `deploy/sre-pack/catalog.json`
- `deploy/sre-pack/sre-core.json`
- `deploy/bin/deftfolk_sre.py`
- `docs/SRE.md`

## Procedure

1. Deftfolk's catalog is the ceiling: actions, targets, the alerts that may trigger each, and every level APPROVE. Host configuration only narrows it. A level above APPROVE needs sre-core's guards for that level first, and changing a level is itself a critical decision (CONTRACT.md). Treat model arguments as untrusted. Unknown actions, extra parameters and targets outside the catalog are rejected.
2. Proposal, signing, approval and execution are sre-core's, pinned by digest in sre-core.json: sre_core/bridge/lib/approvals.py proposes and mirrors, sre_core/actuator.py decides through mm_decision and approval, sre_core/guards.py holds rate limits, the loop breaker, Alertmanager confirmation and postconditions, sre_core/flow runs it on Temporal. Change behaviour there, never in Deftfolk.
3. Preserve the invariant. The agent investigates read-only and proposes; only the actuator acts, once, after an approver's reaction by account ID on the bot's unedited, top-level, non-webhook card whose text states the signed action. A deny wins. The ledger records started before acting. A signature proves integrity, never approval. A Temporal message is never an approval: an activity re-checks it against the chat server.
4. propose and actions reset refuse until sre-core supports them (sre-core#59). SRE_ACTUATOR_MODE picks execute or dry-run. Never repeat a possibly completed action without reconciliation. Keep approval, execution and observed recovery separate.

## Prove the change

In Deftfolk assert every catalog action is APPROVE and maps to a real container, the pin is a digest, a commit and a checksum, provenance fails closed, and propose and reset refuse. In sre-core use fake clocks, fake chat and a recording actuator. Assert zero effects for stale or edited cards, other actors, denial, a stop after approval and invalid targets.

From the target checkout run the relevant checks below, then its required suite. A skipped dependency leaves the associated behavior unverified.

```sh
python3 -B -m unittest discover -s tests -p 'test_sre_pack.py'
python3 -B -m unittest discover -s tests -p 'test_sre_wrapper.py'
```

## Check before you hand off

Report changed contract, test evidence, remaining live checks and rollback in four short bullets. If a gate or required input is absent, stop that action and name the gap.
