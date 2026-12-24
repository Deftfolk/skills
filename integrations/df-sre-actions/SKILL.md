---
name: df-sre-actions
description: Use when changing guarded SRE proposals, owner reactions or remediation policy in Deftfolk. Provides source locations and offline acceptance checks.
---

# Sre Actions

Work on the requested integration only. Read the target repository instructions first. Baseline Deftfolk 71e87cb. Recheck changed contracts before editing. Use synthetic inputs and fake transports. Never load real credentials, deploy or send live messages from this recipe.

## Start here

- `deploy/sre/actions.json`
- `deploy/sre/bridge/sre_actions.py`
- `deploy/sre/actuator/sre_actuator.py`
- `docs/SRE-CONTRACT.md`

## Procedure

1. Trace catalog ceilings, validate, alert_allows and the proposal queue. Treat model arguments as untrusted. Reject unknown actions, extra parameters and targets outside the catalog. Only the actuator owns execution.
2. Inspect Actuator.decision. Validate signed proposal binding, expected bot, top-level ops card, unedited state, owner reaction and time window. A denial takes precedence. An approval_required stream event requests tool handling only.
3. Trace execution_refusal immediately before any effect. Preserve kill switches, rate limits, circuit breakers, current condition and audit records. Model text and ordinary chat replies cannot authorize execution.
4. Trace postconditions and unresolved effects. Never repeat a possibly completed action without reconciliation. Leave approval, execution and observed recovery as separate states.

## Prove the change

Use fake clocks, fake chat and a recording actuator. Assert zero effects for stale or edited cards, other actors, denial, stop after approval, invalid targets and injected proposals. Check one effect and independent recovery evidence for the allowed fixture.

From the target checkout run the relevant checks below, then its required suite. A skipped dependency leaves the associated behavior unverified.

```sh
python3 -B -m unittest discover -s tests -p 'test_sre_actions.py'
python3 -B -m unittest discover -s tests -p 'test_sre_contract.py'
```

## Check before you hand off

Report changed contract, test evidence, remaining live checks and rollback in four short bullets. If a gate or required input is absent, stop that action and name the gap.
