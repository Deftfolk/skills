---
name: df-podman
description: Use when changing the Podman stack, Ansible inputs or deployment wiring in Deftfolk. Provides source locations and offline acceptance checks.
---

# Podman

Work on the requested integration only. Read the target repository instructions first. Baseline Deftfolk 71e87cb. Recheck changed contracts before editing. Use synthetic inputs and fake transports. Never load real credentials, deploy or send live messages from this recipe.

## Start here

- `deploy/kube/deftfolk.yaml`
- `deploy/ansible/roles/inputs/tasks/main.yml`
- `deploy/config.example.env`
- `deploy/bin/deftfolk_doctor.py`
- `deploy/sre-pack/pack.json`

- `deploy/bin/deftfolk`

- `docs/threat-model.md`

## Procedure

1. Trace each input from example through validation and rendering to workload environment, mount or published port. Identify the correct pod boundary. A Kubernetes-style YAML file here does not imply a Kubernetes cluster.
2. Compare pinned versions, read-only mounts, secret references, health probes and startup dependencies. Check how the worker and gateway discover the same release. Separate optional SRE resources from the default path: the SRE agent is sre-core's own pod, every part a container (the observer reads DEFTFOLK_DIR through a read-only mount), installed by `deftfolk sre up` from the pin; Deftfolk reads only its pack (the observer port in the inputs role, the state root in the CLI).
3. Use disposable fixture paths and fake command runners. Compare two renders and a previous-version restore. A changed mount requires checking existing state and rollback compatibility. Never print rendered secrets or run a live converge for a wiring test.

Both Hermes and worker use HERMES_KANBAN_HOME=/opt/data/board. Check the existing board migration and separate mounts. The worker has board write access and read-only profile access. Profile settings and state can still contain sensitive information. Keep the root environment and other App keys outside its mounts.

## Prove the change

Verify repeated application yields no unintended delta, missing input fails early, optional SRE stays optional and a failed upgrade preserves the previous usable release. Distinguish offline render results from service health.

From the target checkout run the relevant checks below, then its required suite. A skipped dependency leaves the associated behavior unverified.

```sh
python3 -B -m unittest discover -s tests -p 'test_ansible.py'
python3 -B -m unittest discover -s tests -p 'test_doctor.py'
python3 -B -m unittest discover -s tests -p 'test_upgrade.py'
```

## Check before you hand off

Report changed contract, test evidence, remaining live checks and rollback in four short bullets. If a gate or required input is absent, stop that action and name the gap.
