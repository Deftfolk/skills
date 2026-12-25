---
name: df-hermes
description: Use when adding a Hermes profile, changing tool permissions or mounting a selected skill in Deftfolk. Provides source locations and offline acceptance checks.
---

# Hermes

Work on the requested integration only. Read the target repository instructions first. Baseline Deftfolk 71e87cb. Recheck changed contracts before editing. Use synthetic inputs and fake transports. Never load real credentials, deploy or send live messages from this recipe.

## Start here

- `crew/hermes/profiles.json`
- `crew/hermes/spec_personas.py`
- `deploy/bin/deftfolk_configure.py`
- `deploy/kube/deftfolk.yaml`
- `crew/personas/pm/SOUL.md`

## Procedure

1. Prefer one task folder in an existing authorized profile. Map the skill to crew/skills/<profile>/<name>/SKILL.md through review. Keep the name equal to the directory, description trigger explicit and the handoff check last. Never mount the entire pack.
2. For a new profile trace its SOUL, manifest, skills volume, identity, jobs and configure_hermes. Personas from personas.json are rendered by spec_personas.py from their mode: expert-bot gets a bot, case-worker and advisor a profile without chat identity. Use a separate worker for a non-chat role.
3. Compare toolsets, disabled defaults and check_low_trust before and after config rendering. Null GitHub app profiles cannot acquire write authority via a prompt. Keep researcher separate from repository, memory and board access. Preserve read-only marketing tools.
4. Inspect only sanitized effective configuration and catalog in an isolated profile. Check skill collisions with native routes. Revert the mount and profile mapping together if discovery changes.

## Prove the change

Extend SkillCapabilities and profile tests. Assert intended skill discovery, rejection of extra tools, no cross-profile files and no writable skill tree. Test runtime isolation separately from the manifest.

From the target checkout run the relevant checks below, then its required suite. A skipped dependency leaves the associated behavior unverified.

```sh
python3 -B -m unittest discover -s tests -p 'test_crew.py'
python3 -B -m unittest discover -s tests -p 'test_hardening.py'
```

## Check before you hand off

Report changed contract, test evidence, remaining live checks and rollback in four short bullets. If a gate or required input is absent, stop that action and name the gap.
