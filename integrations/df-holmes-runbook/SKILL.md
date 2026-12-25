---
name: df-holmes-runbook
description: Use when adding a HolmesGPT runbook, alert mapping or SRE evaluation fixture in Deftfolk. Provides source locations and offline acceptance checks.
---

# Holmes Runbook

Work on the requested integration only. Read the target repository instructions first. Baseline Deftfolk 71e87cb. Recheck changed contracts before editing. Use synthetic inputs and fake transports. Never load real credentials, deploy or send live messages from this recipe.

## Start here

- `deploy/sre-pack/rules/deftfolk.json`
- `deploy/sre-pack/skills/mattermost-down/SKILL.md`
- `deploy/sre-pack/evals/cases/mattermost-down-postgres-oom.json`
- `deploy/sre-pack/pack.json`

## Procedure

1. Decide where the runbook belongs. A Deftfolk symptom (its pods, stop switch, crew release) goes in the pack's skills/, rules/ and evals/cases/. A generic one (crash loop, disk pressure, sandbox health, model endpoint) is sre-core's skills/, rules/core.json and evals/cases. Never copy a core runbook into the pack. Keep both separate from Hermes persona mounts.
2. Set annotations.skill to the exact directory slug. sre-core's skill_for silently falls back to the pack's table, then its default skill, for a missing or malformed name. sre_core.lint flags an alert routed to a skill that does not exist, a skill naming an undefined tool and a non-GET tool. Assert the intended match.
3. Use the real Podman topology and the read-only deftfolk tools only. Record symptom, competing causes, ordered observations, disconfirming signals, stop-switch behavior and what remains unknown. Never infer Kubernetes or Loki availability.
4. Pair a synthetic alert with recorded safe fixtures and independent expected evidence. For a chat outage distinguish database failure from application failure. Add a no-data case and an untrusted instruction in a log. Keep grading outside the runbook. The pack's eval block sets the pass rate and runs; sre_core.evals signs the result against the gate checksum, model and image. Never reuse a result from another model or pin.

## Prove the change

Check the pack against the pinned core: `PYTHONPATH=<sre-core at the pinned commit> python -m sre_core.conformance deploy/sre-pack/pack.json`. Set SRE_CORE_DIR so test_sre_pack.py runs the same check. Report live model quality as unknown until `deftfolk sre eval` has measured it.

From the target checkout run the relevant checks below, then its required suite. A skipped dependency leaves the associated behavior unverified.

```sh
python3 -B -m unittest discover -s tests -p 'test_sre_pack.py'
```

## Check before you hand off

Report changed contract, test evidence, remaining live checks and rollback in four short bullets. If a gate or required input is absent, stop that action and name the gap.
