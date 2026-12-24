---
name: df-research-web
description: Use when connecting SearXNG search, extraction backends or restricted research in Deftfolk. Provides source locations and offline acceptance checks.
---

# Research Web

Work on the requested integration only. Read the target repository instructions first. Baseline Deftfolk 16067ce. Recheck changed contracts before editing. Use synthetic inputs and fake transports. Never load real credentials, deploy or send live messages from this recipe.

## Start here

- `crew/hermes/profiles.json`
- `deploy/bin/deftfolk_configure.py`
- `deploy/searxng/settings.yml`
- `crew/skills/researcher/deep-research/SKILL.md`

## Procedure

1. Separate search discovery from page extraction. Inspect the researcher web.search_backend, endpoint reachability from its workload and provider settings. Check web_extract for supported keys and backend validation before adding any secret.
2. Keep the query public and minimal. Strip repository details, user identifiers and quoted instructions. Do not fetch private endpoints through public research tools or expand shell or repository access.
3. Compare search snippets with current primary evidence. If extraction is unavailable, label snippet-only findings and leave material unknowns open. Route the sourced result to the authorized caller.
4. Preserve rejection of unexpected environment variables and a misplaced FIRECRAWL_API_URL. Scope credentials to the one configured backend.

## Prove the change

Test empty results, search working while extraction fails, malformed backend URL, untrusted page instructions and a profile without the web toolset. Assert no unrelated profile receives provider credentials.

From the target checkout run the relevant checks below, then its required suite. A skipped dependency leaves the associated behavior unverified.

```sh
python3 -B -m unittest discover -s tests -p 'test_crew.py'
python3 -B -m unittest discover -s tests -p 'test_hardening.py'
```

## Check before you hand off

Report changed contract, test evidence, remaining live checks and rollback in four short bullets. If a gate or required input is absent, stop that action and name the gap.
