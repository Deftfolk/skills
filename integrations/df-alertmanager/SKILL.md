---
name: df-alertmanager
description: Use when connecting Prometheus alerts through Alertmanager to Mattermost incident threads in Deftfolk. Provides source locations and offline acceptance checks.
---

# Alertmanager

Work on the requested integration only. Read the target repository instructions first. Baseline Deftfolk 71e87cb. Recheck changed contracts before editing. Use synthetic inputs and fake transports. Never load real credentials, deploy or send live messages from this recipe.

## Start here

- `deploy/sre/alerts.json`
- `deploy/sre/rules_test.yml`
- `deploy/sre/prometheus.yml`
- `deploy/sre/alertmanager.yml`
- `deploy/sre/bridge/sre_bridge.py`

## Procedure

1. Trace the metric producer and scrape job through the expression, hold duration, severity, team and skill annotation. Edit the source alert catalog rather than rendered output. Include healthy, absent and sustained-failure samples.
2. Trace the authenticated POST /alertmanager receiver and handle. Watchdog, severity none and missing fingerprints are skipped. Incident state keys combine fingerprint and startsAt. Repeats should reuse one firing record. Resolution belongs to the original root.
3. Inspect gate before enqueue and worker before investigation. Preserve both stop switches, severity exclusions, cooldown and daily budget. Test the race where the stop is set after enqueue. Never infer a second check without evidence.
4. The SRE post helper returns an empty ID on failure. Distinguish state recorded from notification delivered. Preserve evidence for recovery if chat itself is down. Do not post private data to another channel.

## Prove the change

Simulate wrong bearer, duplicated firing, resolution twice, recurrence with new startsAt, outage and restart. Verify one investigation per eligible firing and inspect lost-root behavior explicitly. Run the repository rule checks where available.

From the target checkout run the relevant checks below, then its required suite. A skipped dependency leaves the associated behavior unverified.

```sh
python3 -B -m unittest discover -s tests -p 'test_sre.py'
```

## Check before you hand off

Report changed contract, test evidence, remaining live checks and rollback in four short bullets. If a gate or required input is absent, stop that action and name the gap.
