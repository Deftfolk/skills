---
name: df-persona-import
description: Use when bringing one portable persona skill into the native Deftfolk crew in Deftfolk. Provides source locations and offline acceptance checks.
---

# Persona Import

Work on the requested integration only. Read the target repository instructions first. Baseline Deftfolk 71e87cb. Recheck changed contracts before editing. Use synthetic inputs and fake transports. Never load real credentials, deploy or send live messages from this recipe.

## Start here

- `crew/hermes/profiles.json`
- `crew/skills/chief-of-staff/conversation/SKILL.md`
- `crew/skills/pm/write-spec/SKILL.md`
- `crew/skills/pm/research/SKILL.md`
- `deploy/kube/deftfolk.yaml`

- `crew/skills/pm/design-discovery/SKILL.md`

## Procedure

1. Start from one existing trigger and one missing behavior. Compare the portable skill with its native counterpart. If already covered, add a regression test or leave it alone. Avoid two handlers with the same trigger.
2. Example mapping for PM: df-scope-change supplies acceptance guidance for write-spec. Preserve the original issue contract, duplicate checks, owner-only approval and native result metadata. For researcher use df-weigh-sources as evidence guidance inside the existing restricted flow. Do not move PM routing authority to the researcher.
3. Choose a reviewed inline amendment or a distinct explicitly routed skill. Preserve exact native names, allowed tools and the final check. Drafting tasks require the entire draft in result. A portable folder outside the mounted profile has no runtime effect.
4. Test one triggering and one non-triggering request with a fake host. Trace mount and discovery separately. For missing profiles propose a role mapping before changing deployment. Do not create a bot just to load a skill.

For a public interface change, keep the accepted design’s compatibility section and a test covering named consumers. A risky unreviewed request belongs in design discovery first. Preserve the native Design card exception for work already assessed there.

## Prove the change

Verify one handler per request, correct owner, no expanded tools, original card contracts and no deployment of grader answers. Compare model behavior on a held-out case separately from syntax and routing checks.

From the target checkout run the relevant checks below, then its required suite. A skipped dependency leaves the associated behavior unverified.

```sh
python3 -B -m unittest discover -s tests -p 'test_crew.py'
python3 -B -m unittest discover -s tests -p 'test_jobs.py'
```

## Check before you hand off

Report changed contract, test evidence, remaining live checks and rollback in four short bullets. If a gate or required input is absent, stop that action and name the gap.
