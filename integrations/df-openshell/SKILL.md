---
name: df-openshell
description: Use when reviewing OpenShell sandbox boundaries, workload policies or rollback in Deftfolk. Provides source locations and offline acceptance checks.
---

# Openshell

Work on the requested integration only. Read the target repository instructions first. Baseline Deftfolk 71e87cb. Recheck changed contracts before editing. Use synthetic inputs and fake transports. Never load real credentials, deploy or send live messages from this recipe.

## Start here

- `deploy/openshell/openshell.json`
- `deploy/openshell/policies/hermes.yaml`
- `deploy/bin/deftfolk_openshell.py`
- `docs/OPENSHELL.md`

## Procedure

1. Deftfolk's OpenShell now serves only the experimental Hermes sandbox. HolmesGPT runs in sre-core's own gateway pod, with sre-core's templates/openshell policy, pinned by digest (D-164). Review that policy in sre-core, not here. Inspect the Hermes policy, startup wrapper and volume declaration. Multiple personas sharing a workload do not gain independent kernel isolation from a profile setting.
2. List the minimum executable paths, mounts, credential sources and destinations required for that task. Check both positive and denied cases against the effective policy. Avoid broad wildcards and unrelated shared writable directories.
3. Trace cmd_up, cmd_status and cmd_rollback. Distinguish a rendered policy from an enforced sandbox. Capture the previous version and health expectations. Treat an unexpected unsandboxed fallback as an unresolved incident.

## Prove the change

Use fake deployment state to check missing binary, missing mount and denied destination. Verify intended local services remain reachable in an authorized sandbox test before claiming enforcement. Never loosen the shared policy to silence unrelated failures.

From the target checkout run the relevant checks below, then its required suite. A skipped dependency leaves the associated behavior unverified.

```sh
python3 -B -m unittest discover -s tests -p 'test_openshell.py'
python3 -B -m unittest discover -s tests -p 'test_hardening.py'
```

## Check before you hand off

Report changed contract, test evidence, remaining live checks and rollback in four short bullets. If a gate or required input is absent, stop that action and name the gap.
