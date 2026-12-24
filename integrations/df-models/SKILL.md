---
name: df-models
description: Use when changing model endpoints, fallback selection, token metering or budget holds in Deftfolk. Provides source locations and offline acceptance checks.
---

# Models

Work on the requested integration only. Read the target repository instructions first. Baseline Deftfolk 16067ce. Recheck changed contracts before editing. Use synthetic inputs and fake transports. Never load real credentials, deploy or send live messages from this recipe.

## Start here

- `crew/models.example.json`
- `crew/spend.example.json`
- `crew/scripts/common/spend.py`
- `deploy/bin/deftfolk_configure.py`
- `crew/workflows/engineer.md`
- `crew/workflows/reviewer.md`

## Procedure

1. Trace template selection and endpoint compatibility. Identify the effective model, role and runtime. Do not infer family from an OpenAI-compatible transport or copy gh-aw fallback behavior to Hermes.
2. Check builder and reviewer separation for primary and fallback combinations. Validate a candidate using matched tasks, same limits, tool calls and schema adherence. Keep placeholders and real endpoint credentials separate.
3. Trace usage_from_artifact, usage_for and check_budget. Reconcile retries, input, cached input and output against prices per million and the applicable time window. Inspect explicit and wildcard pricing. Missing rates must not be treated as free.
4. Preserve required model-free reconciliation for already completed work. Distinguish skipped model work from failed delivery. Report context bytes separately from actual billed tokens.

## Prove the change

Fixture exact and wildcard prices, absent rates, malformed usage, exhausted budget and a fallback crossing role boundaries. Report unknown cost when evidence is missing.

From the target checkout run the relevant checks below, then its required suite. A skipped dependency leaves the associated behavior unverified.

```sh
python3 -B -m unittest discover -s tests -p 'test_spend.py'
python3 -B -m unittest discover -s tests -p 'test_crew.py'
```

## Check before you hand off

Report changed contract, test evidence, remaining live checks and rollback in four short bullets. If a gate or required input is absent, stop that action and name the gap.
