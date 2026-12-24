---
name: df-holmes-runbook
description: Use when adding a HolmesGPT runbook, alert mapping or SRE evaluation fixture in Deftfolk. Provides source locations and offline acceptance checks.
---

# Holmes Runbook

Work on the requested integration only. Read the target repository instructions first. Baseline Deftfolk 16067ce. Recheck changed contracts before editing. Use synthetic inputs and fake transports. Never load real credentials, deploy or send live messages from this recipe.

## Start here

- `deploy/sre/alerts.json`
- `deploy/sre/skills/mattermost-down/SKILL.md`
- `deploy/sre/evals/run_evals.py`
- `deploy/sre/evals/cases/mattermost-down-postgres-oom.json`
- `deploy/sre/bridge/sre_bridge.py`

## Procedure

1. Start with the native deploy/sre/skills format, separate from Hermes persona mounts. Match an existing runbook to the symptom before adding one. Set annotations.skill to the exact directory slug. skill_for silently falls back to container-crashloop for invalid or missing files. Assert the intended match.
2. Use the actual Podman topology and available read-only tools. Record symptom, competing causes, ordered observations, disconfirming signals, stop-switch behavior and what remains unknown. Never infer Kubernetes or Loki availability.
3. Pair a synthetic alert with recorded safe tool responses and independent expected evidence. For a chat outage distinguish database failure from application failure. Add a no-data case and an untrusted instruction in a log. Keep grading answers outside the runbook.
4. Trace grade, gate_sha and model-specific evaluation inputs before changing release qualification. Do not run live model evaluation or reuse stale qualification from a different model.

## Prove the change

Assert every new alert points at its exact skill. Exercise the offline grading logic against a justified answer and an unsupported diagnosis. Report live model quality as unknown until measured.

From the target checkout run the relevant checks below, then its required suite. A skipped dependency leaves the associated behavior unverified.

```sh
python3 -B -m unittest discover -s tests -p 'test_sre.py'
python3 -B -m unittest discover -s tests -p 'test_sre_contract.py'
```

## Check before you hand off

Report changed contract, test evidence, remaining live checks and rollback in four short bullets. If a gate or required input is absent, stop that action and name the gap.
