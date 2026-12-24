---
name: df-github-apps
description: Use when connecting a repository, troubleshooting GitHub App access or changing MCP permissions in Deftfolk. Provides source locations and offline acceptance checks.
---

# Github Apps

Work on the requested integration only. Read the target repository instructions first. Baseline Deftfolk 71e87cb. Recheck changed contracts before editing. Use synthetic inputs and fake transports. Never load real credentials, deploy or send live messages from this recipe.

## Start here

- `deploy/bin/deftfolk_connect.py`
- `crew/apps.json`
- `deploy/bin/deftfolk_configure.py`
- `crew/hermes/profiles.json`

## Procedure

1. Identify which actor failed. Distinguish the operator, installed GitHub App, read-only profile token, MCP tool allowlist and job token. A successful public read proves no write permission.
2. Trace preflight, installation_view, requested_app_permissions and app_permission_gaps. Compare the specific repository selection and requested operation with granted permissions. Never fall back to owner credentials.
3. Compare desired versus observed protection, CODEOWNERS, default branch and lock state through diff_state and conformance. Inspect github_server and check_low_trust for a denied MCP tool. Preserve fork-specific restrictions.
4. Return a minimal permission or configuration delta with rationale. Keep apply and live installation changes outside this task.

## Prove the change

Stub an accessible public repository with denied writes, missing app installation, excessive tool request and stale lock. Assert no credentials in diagnostics and no mutation on failed preflight.

From the target checkout run the relevant checks below, then its required suite. A skipped dependency leaves the associated behavior unverified.

```sh
python3 -B -m unittest discover -s tests -p 'test_connect.py'
python3 -B -m unittest discover -s tests -p 'test_crew.py'
```

## Check before you hand off

Report changed contract, test evidence, remaining live checks and rollback in four short bullets. If a gate or required input is absent, stop that action and name the gap.
