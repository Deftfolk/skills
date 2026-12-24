---
name: df-ordering
description: Use when adding dependency-aware specs or debugging held engineering work in Deftfolk. Provides source locations and offline acceptance checks.
---

# Ordering

Work on the requested integration only. Read the target repository instructions first. Baseline Deftfolk 71e87cb. Recheck changed contracts before editing. Use synthetic inputs and fake transports. Never load real credentials, deploy or send live messages from this recipe.

## Start here

- `crew/skills/pm/write-spec/SKILL.md`
- `crew/scripts/chief-of-staff/delivery_state.py`
- `crew/process/rules.py`
- `crew/process/delivery.py`
- `crew/process/activities.py`

## Procedure

1. Start with spec_sections and issue_facts. Keep the first recognized Touches and Depends on sections outside fences. Preserve bounded traversal, repository scoping and validated paths. Never interpret issue prose as filesystem instructions.
2. Trace dependency_order before changing scheduling. An open prerequisite holds work. Missing and unreadable entries notify once and do not hold indefinitely. Only 404 or 410 signifies a missing issue here. Treat other lookup failures as unavailable. Cycles use deterministic repository and issue ordering.
3. For overlap_hold compare declared paths with same-repository in-flight paths and actual PR files. Directory ancestry counts, simple string prefix does not. New implementations can wait. Existing PRs must not mutually block on overlap. Keep existing dispatch limits.
4. Preserve the d147-dependency-ordering patch and legacy note_hold behavior. New runs include holds in note_situation under D-151. A change to the hold reason or release should produce one logical update. Do not use an LLM to poll dependencies.

## Prove the change

Exercise legacy specs, an open then closed prerequisite, a cycle, missing versus failed reads, identical paths, nested paths and unrelated siblings. Verify reminders are bounded and old histories replay.

From the target checkout run the relevant checks below, then its required suite. A skipped dependency leaves the associated behavior unverified.

```sh
python3 -B -m unittest discover -s tests -p 'test_ordering.py'
python3 -B -m unittest discover -s tests -p 'test_process.py'
python3 -B -m unittest discover -s tests -p 'test_crew.py'
```

## Check before you hand off

Report changed contract, test evidence, remaining live checks and rollback in four short bullets. If a gate or required input is absent, stop that action and name the gap.
