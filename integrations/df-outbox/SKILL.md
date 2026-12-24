---
name: df-outbox
description: Use when repairing research answers, design drafts or the GitHub draft outbox in Deftfolk. Provides source locations and offline acceptance checks.
---

# Outbox

Work on the requested integration only. Read the target repository instructions first. Baseline Deftfolk 71e87cb. Recheck changed contracts before editing. Use synthetic inputs and fake transports. Never load real credentials, deploy or send live messages from this recipe.

## Start here

- `crew/scripts/common/draft_path.py`
- `crew/scripts/pm/answers.py`
- `crew/process/activities.py`
- `crew/actions/propose-draft.yml`

- `crew/skills/pm/repo-practices/SKILL.md`

## Procedure

1. Separate the script-rendered answer from draft publication. Inspect route for exact assignee, prefix, permitted path, size and rejection rules. Keep the complete Markdown in the card result. Summary text alone cannot populate the draft.
2. Trace dispatch_draft to the first connected HQ repository. This step proposes existing content without another model call. Preserve the stop switch. Never invent an issue or PR link.
3. Inspect draft_status. Baseline matching uses time, title, release identity and path. A matching path may represent concurrent work. If adding stronger correlation bind the card and content revision through dispatch and receipt. Treat ambiguous evidence as pending.
4. Keep rejected content private. A successful workflow run alone does not confirm that the intended PR exists or was merged.

Practices: owner/repo proposes an evidence-based AGENTS.md under hq/practices in HQ. The owner decides whether to copy it into the target repository. A continuation to design is not a draft. Check both paths with synthetic results.

## Prove the change

Exercise empty, blocked and oversized results, simultaneous drafts for the same path, failed reads, lost dispatch response and delayed PR. Require a confirmed matching artifact before reporting proposed.

From the target checkout run the relevant checks below, then its required suite. A skipped dependency leaves the associated behavior unverified.

```sh
python3 -B -m unittest discover -s tests -p 'test_outbox.py'
python3 -B -m unittest discover -s tests -p 'test_answers.py'
python3 -B -m unittest discover -s tests -p 'test_process.py'
```

## Check before you hand off

Report changed contract, test evidence, remaining live checks and rollback in four short bullets. If a gate or required input is absent, stop that action and name the gap.
