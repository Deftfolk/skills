---
name: df-sre-actions
description: Use when changing what Deftfolk's SRE agent may change, write approvals or the pinned sre-core release. Provides source locations and offline acceptance checks.
---

# Sre Actions

Work on the requested integration only. Read the target repository instructions first. Baseline Deftfolk 71e87cb. Recheck changed contracts before editing. Use synthetic inputs and fake transports. Never load real credentials, deploy or send live messages from this recipe.

## Start here

- `deploy/sre-pack/sre-core.json`
- `deploy/bin/deftfolk_sre.py`
- `docs/SRE.md`

## Procedure

1. Deftfolk runs on Podman, where sre-core (3.3 or later) investigates and recommends only: there is no upstream remediation tool for Podman, so the agent never changes the stack. Each finding names the cause and the exact command; the owner runs it. Deftfolk carries no action catalog, actuator, playbook or Temporal flow.
2. Where an upstream remediation tool exists (sre-core on Kubernetes), HolmesGPT pauses before a write and sre-core's bridge answers only after an approver's reaction by account ID on the bot's unedited, top-level card whose text states the exact call; a deny wins; the kill switch refuses every write. Change that behaviour in sre-core, never in Deftfolk.
3. The pin is an attested image digest, its commit and the collection checksum. `deftfolk sre up` verifies provenance fail closed and passes DEFTFOLK_DIR to the observer container read-only (`sre_observer_mounts`) for the pack's plugin.
4. A pin bump is a pull request that runs the conformance check and the eval; a change to what the model reads moves the eval gate checksum.

## Prove the change

In Deftfolk assert the pin is a digest, a commit and a checksum, provenance fails closed, the pack has no catalog, actuator or flow, every eval case expects no write, and the wrapper passes the read-only mount. In sre-core use fake chat and a recording HolmesGPT: assert zero writes for stale or edited cards, other actors, a deny and the kill switch.

From the target checkout run the relevant checks below, then its required suite. A skipped dependency leaves the associated behavior unverified.

```sh
python3 -B -m unittest discover -s tests -p 'test_sre_pack.py'
python3 -B -m unittest discover -s tests -p 'test_sre_wrapper.py'
```

## Check before you hand off

Report changed contract, test evidence, remaining live checks and rollback in four short bullets. If a gate or required input is absent, stop that action and name the gap.
