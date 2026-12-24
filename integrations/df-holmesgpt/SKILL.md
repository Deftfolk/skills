---
name: df-holmesgpt
description: Use when integrating HolmesGPT investigation, CLI ask or streaming tool results in Deftfolk. Provides source locations and offline acceptance checks.
---

# Holmesgpt

Work on the requested integration only. Read the target repository instructions first. Baseline Deftfolk 16067ce. Recheck changed contracts before editing. Use synthetic inputs and fake transports. Never load real credentials, deploy or send live messages from this recipe.

## Start here

- `deploy/sre/bridge/sre_bridge.py`
- `deploy/bin/deftfolk_sre.py`
- `deploy/sre/holmes/toolsets.yaml`
- `deploy/sre/prompts/incident.txt`

## Procedure

1. Separate cmd_ask, ask_holmes and investigate. cmd_ask sends a chat_prompt to the loopback /api/chat with ask and model sre. This is a CLI path. The alert bridge uses incident_prompt. Never assume an inbound Mattermost SRE listener exists.
2. For a nonstream fixture return analysis and tool_calls with tool_name and result.status. The bridge counts success and no_data in TOOL_OK. cmd_ask displays total calls. Neither count establishes root cause. Preserve empty telemetry as inconclusive.
3. With a usable catalog investigate sends stream=true and frontend_tools. Follow tool_calling_result, approval_required, ai_answer_end and error through the existing SSE decoder. Exclude proposal tools from grounding. Preserve MAX_ROUNDS and keep proposal handling separate from execution.
4. For a new interactive ask route authenticate the owner, constrain scope, check stops and budget at execution, and use investigation only. Do not treat alert enqueue checks as protection for direct questions.

## Prove the change

Use injected fake send and queue functions. Test a successful observation, only no_data, malformed stream, timeout, no catalog, unknown tool and a tool request embedded in log text. Expect no direct actuation or leaked API key.

From the target checkout run the relevant checks below, then its required suite. A skipped dependency leaves the associated behavior unverified.

```sh
python3 -B -m unittest discover -s tests -p 'test_sre.py'
python3 -B -m unittest discover -s tests -p 'test_sre_actions.py'
```

## Check before you hand off

Report changed contract, test evidence, remaining live checks and rollback in four short bullets. If a gate or required input is absent, stop that action and name the gap.
