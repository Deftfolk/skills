---
name: df-gh-aw
description: Use when editing GitHub Agentic Workflows for implementation, review or verified delivery in Deftfolk. Provides source locations and offline acceptance checks.
---

# Gh Aw

Work on the requested integration only. Read the target repository instructions first. Baseline Deftfolk 71e87cb. Recheck changed contracts before editing. Use synthetic inputs and fake transports. Never load real credentials, deploy or send live messages from this recipe.

## Start here

- `crew/workflows/engineer.md`
- `crew/workflows/reviewer.md`
- `deploy/bin/deftfolk_connect.py`
- `crew/process/activities.py`
- `crew/process/rules.py`

## Procedure

1. Follow compiled_workflows and lock checks from the source Markdown. Keep the distinct builder and reviewer identities, model families and fallback separation. Check generated permission and endpoint changes. Do not hand-edit generated locks.
2. Trace dispatch. Re-read owner, approval timestamp and edits, open PR association, prior runs and budget before effect. Treat API failure as unknown. Reconcile an ambiguous retry before issuing another run.
3. Preserve the exact Acceptance criteria evidence table, one row per numbered criterion in order. For a fix require failing-before evidence. Check test assertions independently on the current head. A complete table can still be wrong.
4. Trace review_outcome. Separate unavailable review, insufficient evidence, revoked scope and actual defects. A new head invalidates prior review. Require authoritative merge evidence before saying merged.

Keep Engineer concurrency grouped by issue without cancelling an active run. Reviewer concurrency is per PR and a newer review may replace an older one for that PR. Verify another issue or PR is unaffected.

## Prove the change

Exercise stale approval, duplicate dispatch, missing row, test that asserts nothing, changed PR head, review outage and superseded PR. Check the native compiler separately from YAML parsing.

From the target checkout run the relevant checks below, then its required suite. A skipped dependency leaves the associated behavior unverified.

```sh
python3 -B -m unittest discover -s tests -p 'test_workflow_yaml.py'
python3 -B -m unittest discover -s tests -p 'test_crew.py'
python3 -B -m unittest discover -s tests -p 'test_process.py'
```

## Check before you hand off

Report changed contract, test evidence, remaining live checks and rollback in four short bullets. If a gate or required input is absent, stop that action and name the gap.
