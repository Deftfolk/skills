# Deftfolk Skills

**Give a coding agent one integration task without making it rediscover the whole stack.** Pick a guide for the code being changed, a persona skill for a judgment call, or a playbook for a team handoff.

| Choose | Use it for | Example |
|---|---|---|
| [19 integration guides](#integration-guides) | Implementing and debugging Deftfolk | [Keep async Mattermost replies in one thread](integrations/df-mattermost-thread/SKILL.md) |
| [31 skills across 24 personas](#persona-directory) | Giving a worker a bounded task | [Reproduce a field issue](skills/fde/df-isolate-field-issue/SKILL.md) |
| [10 team playbooks](#team-playbooks) | Deciding who takes the next step | [Field investigation through verification](workflows/field.json) |

The guides reference [Deftfolk 16067ce](https://github.com/Deftfolk/deftfolk/tree/16067ce0c238ba912c52fb5dbdac6f53971fb7f9). These instructions do not install bots, change permissions or start workflows.

## Start in Claude Code

Use sibling checkouts named `skills` and `deftfolk`. Run these commands from the parent folder, skipping clones you already have. The selector needs Python 3.10+ and the standard library.

```sh
git clone https://github.com/Deftfolk/skills.git skills
git clone https://github.com/Deftfolk/deftfolk.git deftfolk
cd deftfolk
python3 ../skills/tools/pick.py --list
```

**Already in a Claude Code session?** Paste this from the Deftfolk repository, replacing the example task as needed.

```text
Follow this checkout's AGENTS.md. Run python3 ../skills/tools/pick.py mattermost-thread --repo .
Use that one guide and inspect the named code paths. Trace a delayed reply
back to its original thread. Find where the root ID is lost and propose the
smallest compatible fix and a regression test for a lost post response.
Report current behavior separately from proposed behavior. No live calls.
```

**Starting a fresh session?** Create a temporary local plugin containing only the guides you select. This example covers an owner asking HolmesGPT a question in Mattermost.

```sh
plugin_dir="$(python3 ../skills/tools/pick.py sre-chat holmesgpt --repo . --plugin)" &&
  claude --plugin-dir "$plugin_dir"
```

In Claude Code, invoke `/deftfolk:df-sre-chat` and describe the task. For example, ask for an offline demonstration where a repeated mention starts one investigation and an unauthorized mention starts none. The proposed chat path is separate from existing alert posts and CLI questions.

The plugin is a temporary snapshot. It contains a manifest and selected Markdown files only. No hooks, credential setup or changes to your checkout. Restart without the flag to omit it. Regenerate after changing a guide. See [Claude Code local plugins](https://code.claude.com/docs/en/plugins/overview) and the [manifest reference](https://code.claude.com/docs/en/plugins/manifest-reference). The [short project instructions](CLAUDE.md) apply when working in this repository. A sibling checkout does not automatically load them.

## Keep context small

- Run `python3 ../skills/tools/pick.py holmesgpt --repo .` for one guide or add a specific persona name such as `df-triage-impact`. Plain output works with any harness. The selector never calls a model.
- The HolmesGPT guide alone is 2,378 UTF-8 bytes in this revision. The full set of skill bodies with frontmatter is 104,994 bytes. These are file sizes. Actual token use depends on the model, source reads, history and tool output.
- With `--repo`, the selector compares only mapped integration source and test files against [the reviewed hashes](routes.json). A missing or changed file stops export and lists the affected paths. Compare those files with the baseline before relying on the recipe. A match cannot verify live configuration, transitive dependencies or model behavior.
- For a full compatibility check run `python3 ../skills/tools/pick.py --check-all --repo .`. For focused work start with a single guide. Never send credentials, full logs or unrelated repositories into context.

## Integration guides

Use the key in the first column with `pick.py`. Each guide names the relevant files, decision points, proposed checks and targeted test commands. Run those commands in the Deftfolk checkout. Tests described as additions are acceptance criteria for the implementer.

| Key | Use when | Collaborators |
|---|---|---|
| [mattermost](integrations/df-mattermost/SKILL.md) | configuring Mattermost bot identities, owner mentions or silent replies | chief-of-staff, platform |
| [mattermost-thread](integrations/df-mattermost-thread/SKILL.md) | carrying a Mattermost request through asynchronous replies, retries or handoffs | chief-of-staff, product-engineer |
| [hermes](integrations/df-hermes/SKILL.md) | adding a Hermes profile, changing tool permissions or mounting a selected skill | platform, chief-of-staff |
| [kanban](integrations/df-kanban/SKILL.md) | routing Hermes Kanban cards, research delegation or blocked assignments | chief-of-staff, pm, researcher |
| [outbox](integrations/df-outbox/SKILL.md) | repairing research answers, design drafts or the GitHub draft outbox | pm, marketing, researcher |
| [holmesgpt](integrations/df-holmesgpt/SKILL.md) | integrating HolmesGPT investigation, CLI ask or streaming tool results | sre, ai-evaluator |
| [holmes-runbook](integrations/df-holmes-runbook/SKILL.md) | adding a HolmesGPT runbook, alert mapping or SRE evaluation fixture | sre, ai-evaluator |
| [alertmanager](integrations/df-alertmanager/SKILL.md) | connecting Prometheus alerts through Alertmanager to Mattermost incident threads | sre, platform |
| [sre-actions](integrations/df-sre-actions/SKILL.md) | changing guarded SRE proposals, owner reactions or remediation policy | sre, security |
| [temporal](integrations/df-temporal/SKILL.md) | changing Temporal workflow history, retry semantics or durable handoffs | platform, chief-of-staff |
| [github-apps](integrations/df-github-apps/SKILL.md) | connecting a repository, troubleshooting GitHub App access or changing MCP permissions | platform, security |
| [gh-aw](integrations/df-gh-aw/SKILL.md) | editing GitHub Agentic Workflows for implementation, review or verified delivery | engineer, reviewer |
| [openshell](integrations/df-openshell/SKILL.md) | reviewing OpenShell sandbox boundaries, workload policies or rollback | security, platform |
| [models](integrations/df-models/SKILL.md) | changing model endpoints, fallback selection, token metering or budget holds | finops, ai-evaluator |
| [research-web](integrations/df-research-web/SKILL.md) | connecting SearXNG search, extraction backends or restricted research | researcher, pm |
| [podman](integrations/df-podman/SKILL.md) | changing the Podman stack, Ansible inputs or deployment wiring | platform, sre |
| [sre-chat](integrations/df-sre-chat/SKILL.md) | designing a read-only Mattermost to HolmesGPT question path for ops | sre, security |
| [persona-import](integrations/df-persona-import/SKILL.md) | bringing one portable persona skill into the native Deftfolk crew | chief-of-staff, platform |
| [ordering](integrations/df-ordering/SKILL.md) | adding dependency-aware specs or debugging held engineering work | pm, engineer, chief-of-staff |

### Which path should I change?

| Symptom | Start here | Boundary to preserve |
|---|---|---|
| The PM ignores a mention | `mattermost` | Check identity and owner filtering before opening permissions. |
| A direct reply is threaded but the later PR notice is elsewhere | `mattermost-thread` | The gateway and Temporal use different senders. |
| An alert reaches ops but the diagnosis lacks observations | `holmesgpt` | A tool returning no data cannot establish the cause. |
| The wrong incident instructions were selected | `holmes-runbook` | Validate the native SRE annotation and folder mapping. |
| A human wants to ask SRE in chat | `sre-chat` | Proposed read-only route. Preserve separate actuator approval. |
| A portable skill duplicates a native one | `persona-import` | Keep one authoritative handler and preserve its native contract. |

## Hermes and other workers

1. Choose a persona below. Open its skill and provide the listed inputs with a scoped request. Return the result to the caller. Missing evidence should produce a bounded question or a blocked result.
2. For a harness that supports Agent Skills, expose the selected skill directories under its configured skills root. For other workers pass the selected Markdown body as reviewed task guidance. Tool permissions and sandboxing must be enforced outside the prompt.
3. For Hermes, the contents of one persona directory belong under that profile's skills root. For example, stage just the field skills in a fresh directory from this repository root.

```sh
stage="$(mktemp -d)" && mkdir "$stage/skills" && cp -R skills/fde/. "$stage/skills/"
```

Inspect the staged files before mounting them read-only in an isolated test profile. Confirm the catalog contains the expected names and run a synthetic case. Avoid replacing an existing profile's skills mount. See [integration notes](docs/integration.md) for current Deftfolk contracts.

## Persona directory

[personas.json](personas.json) maps every role to a suggested host and unique skill names. Existing profile means the role exists in the referenced Deftfolk pack. **None of these new skills is automatically installed.** An on-demand role can run inside a suitably restricted worker. An optional bridge needs separate integration.

| Persona | Presence | Suggested host | Skills |
|---|---|---|---|
| Chief of Staff | existing-profile | Hermes | [route-intent](skills/chief-of-staff/df-route-intent/SKILL.md), [unblock-portfolio](skills/chief-of-staff/df-unblock-portfolio/SKILL.md) |
| Product Manager | existing-profile | Hermes | [frame-outcome](skills/pm/df-frame-outcome/SKILL.md), [scope-change](skills/pm/df-scope-change/SKILL.md), [close-outcome](skills/pm/df-close-outcome/SKILL.md) |
| Researcher | existing-profile | Hermes restricted research | [weigh-sources](skills/researcher/df-weigh-sources/SKILL.md) |
| Product Engineer | proposed-bot | Read-only Hermes or scoped advisory worker | [design-behavior](skills/product-engineer/df-design-behavior/SKILL.md) |
| Forward Deployed Engineer | on-demand | Project-scoped field worker | [isolate-field-issue](skills/fde/df-isolate-field-issue/SKILL.md), [verify-field-rollout](skills/fde/df-verify-field-rollout/SKILL.md) |
| Site Reliability Engineer | optional-bridge | HolmesGPT or read-only incident worker | [triage-impact](skills/sre/df-triage-impact/SKILL.md), [confirm-recovery](skills/sre/df-confirm-recovery/SKILL.md) |
| Marketing and Communications | existing-profile | Hermes draft-only | [position-value](skills/marketing/df-position-value/SKILL.md), [draft-release](skills/marketing/df-draft-release/SKILL.md) |
| Software Engineer | worker | Isolated implementation runner | [implement-scope](skills/engineer/df-implement-scope/SKILL.md), [repair-findings](skills/engineer/df-repair-findings/SKILL.md) |
| Independent Code Reviewer | worker | Separate read-only review runner | [verify-candidate](skills/reviewer/df-verify-candidate/SKILL.md) |
| Solution Architect | on-demand | Read-only technical worker | [record-decision](skills/architect/df-record-decision/SKILL.md) |
| UX Designer | on-demand | Design critique worker | [test-journey](skills/ux-designer/df-test-journey/SKILL.md) |
| User Researcher | on-demand | Restricted qualitative analysis | [synthesize-feedback](skills/user-researcher/df-synthesize-feedback/SKILL.md) |
| QA Engineer | worker | Isolated test runner | [challenge-behavior](skills/qa/df-challenge-behavior/SKILL.md) |
| Security Engineer | on-demand | Independent defensive policy review | [assess-boundaries](skills/security/df-assess-boundaries/SKILL.md) |
| Platform Engineer | on-demand | Scoped infrastructure planner | [plan-environment](skills/platform/df-plan-environment/SKILL.md) |
| Performance Engineer | worker | Bounded benchmark runner | [compare-load](skills/performance/df-compare-load/SKILL.md) |
| Data and AI Engineer | on-demand | Isolated data worker | [validate-data-change](skills/data-ai/df-validate-data-change/SKILL.md) |
| AI Evaluation Engineer | worker | Independent evaluation runner | [evaluate-agent](skills/ai-evaluator/df-evaluate-agent/SKILL.md) |
| Release Engineer | worker | Deterministic release checks | [check-release](skills/release/df-check-release/SKILL.md) |
| Technical Writer | on-demand | Documentation worker | [document-task](skills/technical-writer/df-document-task/SKILL.md) |
| Product Analyst | on-demand | Read-only metrics worker | [measure-outcome](skills/product-analyst/df-measure-outcome/SKILL.md) |
| Support Engineer | on-demand | Restricted support worker | [classify-case](skills/support/df-classify-case/SKILL.md) |
| FinOps Analyst | on-demand | Deterministic usage accounting | [account-usage](skills/finops/df-account-usage/SKILL.md) |
| Open-source Maintainer | on-demand | Scoped contribution worker | [prepare-upstream](skills/upstream-maintainer/df-prepare-upstream/SKILL.md) |

## Team playbooks

Read the [coordination contract and evaluation scenarios](docs/team.md) before implementing an adapter. The graphs are declarative examples. They do not start processes, connect accounts or provide workflow durability.

| Playbook | Lead | Trigger |
|---|---|---|
| [ai-quality](workflows/ai-quality.json) | ai-evaluator | A proposed model or pipeline change needs a matched comparison. |
| [communications](workflows/communications.json) | marketing | An owner requests documentation or a release message. |
| [delivery](workflows/delivery.json) | product-engineer | An approved-scope candidate needs implementation and independent verification. |
| [discovery](workflows/discovery.json) | pm | A proposal needs evidence before committing to a change. |
| [field](workflows/field.json) | fde | A user reports environment-specific behavior. |
| [follow-up](workflows/follow-up.json) | chief-of-staff | A request is overdue or an owner wants a status digest. |
| [incident](workflows/incident.json) | sre | An alert or report indicates active service impact. |
| [release](workflows/release.json) | release | A merged revision is considered for rollout. |
| [risk](workflows/risk.json) | security | A planned change touches permissions, personal data or shared infrastructure. |
| [upstream](workflows/upstream.json) | upstream-maintainer | An owner nominates an upstream project or maintainer request. |

## Validate and extend

Run `python3 -B -m unittest discover -s tests -v` with Python 3.10 or later. The tests use the standard library and check catalog consistency, Markdown conventions, graph reachability, skill ownership and example paths. They do not simulate model judgment or prove enforcement.

To contribute, add a task-specific `skills/<persona>/df-<action>/SKILL.md`, register it in the catalog and table, then reference it in a playbook with explicit success and failure behavior. Preserve existing names. Version changed graphs before consumers pin them. Keep credentials, runtime configuration, customer records and evaluation answers outside the skills tree.

[MIT license](LICENSE)
