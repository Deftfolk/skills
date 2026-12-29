---
name: df-holmesgpt
description: Use when integrating HolmesGPT investigation, CLI ask or streaming tool results in Deftfolk. Provides source locations and offline acceptance checks.
---

# Holmesgpt

Work on the requested integration only. Read the target repository instructions first. Baseline Deftfolk 71e87cb. Recheck changed contracts before editing. Use synthetic inputs and fake transports. Never load real credentials, deploy or send live messages from this recipe.

## Start here

- `deploy/bin/deftfolk_sre.py`
- `deploy/sre-pack/pack.json`
- `deploy/sre-pack/toolsets/deftfolk.yaml`
- `deploy/sre-pack/model_list.yaml`
- `docs/SRE.md`

## Procedure

1. Deftfolk's SRE agent runs on sre-core, pinned by image digest in deploy/sre-pack/sre-core.json (D-164). Deftfolk owns only product facts: the pack's holmes block, its tool prefix, its read-only deftfolk_state tool and the model name from model.env. Investigation, prompts and the stream loop are sre-core's: sre_core/bridge (prompting.py, lib/llm.py run_holmes and run_holmes_streaming), templates/prompts and templates/holmes. Change behaviour there, through sre-core's own review, never by copying it into Deftfolk.
2. Separate cmd_ask from the alert path. cmd_ask posts a question to HolmesGPT through sre-core's OpenShell gateway and is investigate-only. Alerts reach sre-core's bridge, which builds the incident prompt and streams it. On Podman no upstream remediation tool exists, so the agent explains and recommends the exact command and the owner runs it. Never assume a Deftfolk-side listener exists.
3. A tool returning no data is not an observation. sre-core's tool_counts separates calls from successes; neither establishes root cause. Preserve empty telemetry as inconclusive. A new Deftfolk tool is GET-only, routed through the host observer and named with the pack's prefix.
4. A change to what the model reads (pack toolsets or skills, or the pinned core's prompts) moves the eval gate checksum. `deftfolk sre up` then refuses until `deftfolk sre eval` passes again. Bumping the pin is a pull request that runs the conformance check and the eval.

## Prove the change

Use fake runners and a fake gateway. In Deftfolk, test the pin, provenance failing closed, ask without a question and that the wrapper holds no SRE implementation. For a behaviour change in sre-core, test a successful observation, only no_data, malformed stream, timeout, unknown tool and a tool request embedded in log text there. Expect no direct actuation or leaked API key.

From the target checkout run the relevant checks below, then its required suite. A skipped dependency leaves the associated behavior unverified.

```sh
python3 -B -m unittest discover -s tests -p 'test_sre_wrapper.py'
python3 -B -m unittest discover -s tests -p 'test_sre_pack.py'
```

## Check before you hand off

Report changed contract, test evidence, remaining live checks and rollback in four short bullets. If a gate or required input is absent, stop that action and name the gap.
