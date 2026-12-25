---
name: df-alertmanager
description: Use when connecting Prometheus alerts through Alertmanager to Mattermost incident threads in Deftfolk. Provides source locations and offline acceptance checks.
---

# Alertmanager

Work on the requested integration only. Read the target repository instructions first. Baseline Deftfolk 71e87cb. Recheck changed contracts before editing. Use synthetic inputs and fake transports. Never load real credentials, deploy or send live messages from this recipe.

## Start here

- `deploy/sre-pack/rules/deftfolk.json`
- `deploy/sre-pack/pack.json`
- `deploy/sre-pack/owners.json`
- `deploy/sre-pack/plugins.py`

## Procedure

1. Deftfolk supplies facts only: its alert rules, the pack's routing (severities, never_investigate, default owner and team), owners per pod, the critical channel and the gauges plugins.py adds (stop switch, crew release). Prometheus, Alertmanager and their configuration are sre-core's templates/monitoring, rendered and installed from the pinned release (D-164). Edit the pack, never rendered output.
2. Trace the metric producer and scrape job through the expression, hold duration, severity, team and skill annotation. A metric a rule uses must exist; sre_core.lint checks the rule routes to a real skill. Include healthy, absent and sustained-failure samples.
3. The incident loop is sre-core's sre_core/bridge/lib/incident.py. It reads Alertmanager, keys incidents by fingerprint, skips never_investigate alerts, relays every critical alert to the critical channel without a model call, and caps runs per tick and per day. Preserve the kill switch (`deftfolk sre disable`): alerts still post, nothing is investigated. Change that behaviour in sre-core, not here.
4. Distinguish state recorded from notification delivered. Preserve evidence if chat itself is down. Never post private data to another channel. The actuator confirms a trigger in Alertmanager itself before any action (CONTRACT.md guard 1).

## Prove the change

In Deftfolk check the pack shape and run sre-core's conformance and lint against it at the pinned commit. In sre-core simulate a duplicated firing, resolution twice, recurrence, a critical relay during a model outage and restart. Verify one investigation per eligible firing.

From the target checkout run the relevant checks below, then its required suite. A skipped dependency leaves the associated behavior unverified.

```sh
python3 -B -m unittest discover -s tests -p 'test_sre_pack.py'
```

## Check before you hand off

Report changed contract, test evidence, remaining live checks and rollback in four short bullets. If a gate or required input is absent, stop that action and name the gap.
