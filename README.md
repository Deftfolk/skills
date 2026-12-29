# Deftfolk Skills

**Start here** — [Claude Code assignment](docs/CLAUDE-CODE.md) · [Adversarial readiness audit](docs/readiness.md) · [First end-to-end journey](journeys/walkthrough.md)

**Give a coding agent one integration task without making it rediscover the whole stack.** Pick a guide for the code being changed, a persona skill for a judgment call, or a playbook for a team handoff.

| Choose | Use it for | Example |
|---|---|---|
| [22 integration guides](#integration-guides) | Implementing and debugging Deftfolk | [Keep async Mattermost replies in one thread](integrations/df-mattermost-thread/SKILL.md) |
| [52 skills across 40 personas](#persona-directory) | Giving a worker a bounded task | [Reproduce a field issue](skills/fde/df-isolate-field-issue/SKILL.md) |
| [22 team playbooks](#team-playbooks) | Deciding who takes the next step | [Field investigation through verification](workflows/field.json) |

The guides reference [Deftfolk 71e87cb](https://github.com/Deftfolk/deftfolk/tree/71e87cb7844ea19055a35364d7ce43d80d59320c). These instructions do not install bots, change permissions or start workflows.

## Start with a user journey

Read [one request across field, engineering and release](journeys/walkthrough.md) or [choose one of 22 scenarios](journeys/README.md). Every workflow has a synthetic opening, visible thread turns, stage transitions, evidence gates, a changed-evidence case and acceptance criteria. These are test fixtures for the implementer. They do not represent live runs.

See [how the FDE works with practitioners](docs/field-engineering.md), [the field engagement example](journeys/field-engagement.md) and [how teammates should sound in Mattermost](docs/voice.md).

## Visible peer conversations

The intended experience is for teammates to ask, challenge, revise and hand off work directly in the relevant Mattermost channel thread. The owner can watch or join without relaying messages. Roles without bot accounts speak through an explicitly attributed relay. Keep polling and retries quiet. Existing approval rules still apply to consequential actions.

Start with the [conversation example and protocol](docs/mattermost.md), [implementation skill](integrations/df-peer-dialogue/SKILL.md) and [offline routing tests](tests/test_conversation.py). The live gateway still needs a peer adapter. From this repository, use `python3 tools/pick.py peer-dialogue --repo ../deftfolk`.

## Who should answer?

Use [the role matrix](docs/roles.md) for all 40 roles, their triggers, outputs and when to stay silent. Use [Mattermost](docs/mattermost.md) for user interactions and [Temporal](docs/temporal.md) for handoff and recovery design. [operations.json](operations.json) maps trusted events to entry points and evidence gates.

| Decision | Lead | Pull in only when needed |
|---|---|---|
| What should we stop to make room? | Chief Product Officer | PM, engineering manager, CTO, CFO and human owner |
| Should we adopt a shared platform? | CTO | Architect, SRE, security, finance |
| Who is this release for? | CMO | Product marketing verifies claims, marketing drafts, growth measures adoption |
| Can we meet this account's requirements? | Sales | Solutions engineer tests fit. CRO handles exceptions. Humans own commitments. |
| Is the customer getting the intended result? | Customer success | Support triages, FDE validates the environment, PM follows recurring gaps |
| What happens during an outage? | SRE | Human incident commander owns high-impact choices. The SRE agent recommends; a human acts. |

The owner retains CEO decisions. Existing Deftfolk bot profiles remain unchanged. New CTO, CMO and Product Engineer identities are optional. Sales and Customer Success need tested account isolation before activation. Start other roles as bounded workers or advisors.

### Read only the next handoff

From this repository run the following offline previews.

```sh
python3 tools/plan.py sales
python3 tools/plan.py sales qualify --outcome evaluate --body
python3 tools/plan.py sales agreement
python3 tools/plan.py launch proof --outcome unsupported
```

The second command selects the solutions engineer. The third shows an external evidence gate without a worker prompt. The fourth stops the launch for missing evidence. These previews perform no actions. The [offline transition example](tools/contract.py) shows how to reject stale, duplicate or mismatched receipts with host-supplied verification.

## Start in Claude Code

Use sibling checkouts named `skills` and `deftfolk`. Run these commands from the parent folder, skipping clones you already have. The selector needs Python 3.10+ and the standard library.

```sh
git clone https://github.com/Deftfolk/skills.git skills
git clone https://github.com/Deftfolk/deftfolk.git deftfolk
cd deftfolk
python3 ../skills/tools/pick.py --list
```

**Already in Claude Code in the runtime checkout?** Point the session at the assignment explicitly. This works with the sibling layout above. The local plugin only packages selected skills.

```text
Read ../skills/docs/CLAUDE-CODE.md and follow it for the first offline integration slice. Follow this repository's AGENTS.md. Do not deploy.
```

**Starting a fresh session?** Create a temporary local plugin containing only the guides you select. This example covers an owner asking HolmesGPT a question in Mattermost.

```sh
plugin_dir="$(python3 ../skills/tools/pick.py sre-chat holmesgpt --repo . --plugin)" &&
  claude --plugin-dir "$plugin_dir"
```

In Claude Code, invoke `/deftfolk:df-sre-chat` and describe the task. For example, ask for an offline demonstration where a repeated mention starts one investigation and an unauthorized mention starts none. The chat path is sre-core's, pinned by digest; Deftfolk's pack only names its channels and bots. It stays separate from alert posts, CLI questions and the actuator's approval card.

The plugin is a temporary snapshot. It contains a manifest and selected Markdown files only. No hooks, credential setup or changes to your checkout. Restart without the flag to omit it. Regenerate after changing a guide. See [Claude Code local plugins](https://code.claude.com/docs/en/plugins/overview) and the [manifest reference](https://code.claude.com/docs/en/plugins/manifest-reference). The [short project instructions](CLAUDE.md) apply when working in this repository. A sibling checkout does not automatically load them.

## Keep context small

- Run `python3 ../skills/tools/pick.py holmesgpt --repo .` for one guide or add a specific persona name such as `df-triage-impact`. Plain output works with any harness. The selector never calls a model.
- The HolmesGPT guide alone is 2,913 UTF-8 bytes in this revision. The full set of skill bodies with frontmatter is 177,911 bytes. These are file sizes. Actual token use depends on the model, source reads, history and tool output.
- With `--repo`, the selector compares only mapped integration source and test files against [the reviewed hashes](routes.json). A missing or changed file stops export and lists the affected paths. Compare those files with the baseline before relying on the recipe. A match cannot verify live configuration, transitive dependencies or model behavior.
- For a full compatibility check run `python3 ../skills/tools/pick.py --check-all --repo .`. For focused work start with a single guide. Never send credentials, full logs or unrelated repositories into context.

## Integration guides

Use the key in the first column with `pick.py`. Each guide names the relevant files, decision points, proposed checks and targeted test commands. Run those commands in the Deftfolk checkout. Tests described as additions are acceptance criteria for the implementer.

| Key | Use when | Collaborators |
|---|---|---|
| [peer-dialogue](integrations/df-peer-dialogue/SKILL.md) | autonomous teammate conversations in channel threads | chief-of-staff, pm, product-engineer, sre |
| [mattermost](integrations/df-mattermost/SKILL.md) | configuring Mattermost bot identities, owner mentions or silent replies | chief-of-staff, platform |
| [mattermost-thread](integrations/df-mattermost-thread/SKILL.md) | carrying a Mattermost request through asynchronous replies, retries or handoffs | chief-of-staff, product-engineer |
| [hermes](integrations/df-hermes/SKILL.md) | adding a Hermes profile, changing tool permissions or mounting a selected skill | platform, chief-of-staff |
| [kanban](integrations/df-kanban/SKILL.md) | routing Hermes Kanban cards, research delegation or blocked assignments | chief-of-staff, pm, researcher |
| [outbox](integrations/df-outbox/SKILL.md) | repairing research answers, design drafts or the GitHub draft outbox | pm, marketing, researcher |
| [holmesgpt](integrations/df-holmesgpt/SKILL.md) | integrating HolmesGPT investigation, CLI ask or streaming tool results | sre, ai-evaluator |
| [holmes-runbook](integrations/df-holmes-runbook/SKILL.md) | adding a HolmesGPT runbook, alert mapping or SRE evaluation fixture | sre, ai-evaluator |
| [alertmanager](integrations/df-alertmanager/SKILL.md) | connecting Prometheus alerts through Alertmanager to Mattermost incident threads | sre, platform |
| [sre-actions](integrations/df-sre-actions/SKILL.md) | changing what the SRE agent may change, write approvals or the pinned sre-core release | sre, security |
| [temporal](integrations/df-temporal/SKILL.md) | changing Temporal workflow history, retry semantics or durable handoffs | platform, chief-of-staff |
| [github-apps](integrations/df-github-apps/SKILL.md) | connecting a repository, troubleshooting GitHub App access or changing MCP permissions | platform, security |
| [gh-aw](integrations/df-gh-aw/SKILL.md) | editing GitHub Agentic Workflows for implementation, review or verified delivery | engineer, reviewer |
| [openshell](integrations/df-openshell/SKILL.md) | reviewing OpenShell sandbox boundaries, workload policies or rollback | security, platform |
| [models](integrations/df-models/SKILL.md) | changing model endpoints, fallback selection, token metering or budget holds | finops, ai-evaluator |
| [research-web](integrations/df-research-web/SKILL.md) | connecting SearXNG search, extraction backends or restricted research | researcher, pm |
| [podman](integrations/df-podman/SKILL.md) | changing the Podman stack, Ansible inputs or deployment wiring | platform, sre |
| [sre-chat](integrations/df-sre-chat/SKILL.md) | changing the read-only Mattermost to HolmesGPT question path for ops | sre, security |
| [persona-import](integrations/df-persona-import/SKILL.md) | bringing one portable persona skill into the native Deftfolk crew | chief-of-staff, platform |
| [ordering](integrations/df-ordering/SKILL.md) | adding dependency-aware specs or debugging held engineering work | pm, engineer, chief-of-staff |
| [team-intake](integrations/df-team-intake/SKILL.md) | implementing multi-persona Mattermost intake and safe delegation | chief-of-staff, pm, sales |
| [team-transitions](integrations/df-team-transitions/SKILL.md) | mapping a product team playbook to versioned Temporal transitions | platform, chief-of-staff, engineering-manager |

### Which path should I change?

| Symptom | Start here | Boundary to preserve |
|---|---|---|
| The PM ignores a mention | `mattermost` | Check identity and owner filtering before opening permissions. |
| A direct reply is threaded but the later PR notice is elsewhere | `mattermost-thread` | The gateway and Temporal use different senders. |
| An alert reaches ops but the diagnosis lacks observations | `holmesgpt` | A tool returning no data cannot establish the cause. |
| The wrong incident instructions were selected | `holmes-runbook` | Validate the native SRE annotation and folder mapping. |
| A human wants to ask SRE in chat | `sre-chat` | Read-only route in sre-core. A chat reply never approves a write. |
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
| Forward Deployed Engineer | case-worker | Account-scoped field engineer | [isolate-field-issue](skills/fde/df-isolate-field-issue/SKILL.md), [verify-field-rollout](skills/fde/df-verify-field-rollout/SKILL.md), [learn-field-work](skills/fde/df-learn-field-work/SKILL.md), [build-field-trial](skills/fde/df-build-field-trial/SKILL.md), [transfer-field-learning](skills/fde/df-transfer-field-learning/SKILL.md) |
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
| Chief Technology Officer | proposed-bot | Read-only executive advisor | [decide-technology](skills/cto/df-decide-technology/SKILL.md) |
| Chief Product Officer | on-demand | Scoped advisory worker | [allocate-portfolio](skills/cpo/df-allocate-portfolio/SKILL.md) |
| Chief Marketing Officer | proposed-bot | Read-only market strategy advisor | [set-market-strategy](skills/cmo/df-set-market-strategy/SKILL.md) |
| Chief Revenue Officer | on-demand | Scoped advisory worker | [assess-commercial-fit](skills/cro/df-assess-commercial-fit/SKILL.md) |
| Chief Financial Officer | on-demand | Restricted financial planning worker | [compare-economics](skills/cfo/df-compare-economics/SKILL.md) |
| Engineering Manager | on-demand | Delivery planning worker | [sequence-capacity](skills/engineering-manager/df-sequence-capacity/SKILL.md) |
| Product Marketing Manager | on-demand | Evidence and positioning worker | [substantiate-claims](skills/product-marketing/df-substantiate-claims/SKILL.md) |
| Sales Lead | proposed-bot | Private account-scoped advisor | [qualify-opportunity](skills/sales/df-qualify-opportunity/SKILL.md), [prepare-account-transfer](skills/sales/df-prepare-account-transfer/SKILL.md) |
| Solutions Engineer | on-demand | Isolated demonstration worker | [prove-fit](skills/solutions-engineer/df-prove-fit/SKILL.md) |
| Customer Success Lead | proposed-bot | Private account-scoped advisor | [plan-adoption](skills/customer-success/df-plan-adoption/SKILL.md), [review-retention](skills/customer-success/df-review-retention/SKILL.md) |
| Revenue Operations Analyst | on-demand | Restricted commercial records analyst | [reconcile-pipeline](skills/revops/df-reconcile-pipeline/SKILL.md) |
| Growth Analyst | on-demand | Controlled experiment planner | [design-growth-test](skills/growth/df-design-growth-test/SKILL.md) |
| Partnerships Lead | on-demand | Scoped advisory worker | [screen-partner](skills/partnerships/df-screen-partner/SKILL.md) |
| Legal Operations Specialist | on-demand | Restricted issue spotting worker | [flag-obligations](skills/legal/df-flag-obligations/SKILL.md) |
| Privacy Specialist | on-demand | Restricted data-flow analyst | [review-data-use](skills/privacy/df-review-data-use/SKILL.md) |
| Developer Relations Specialist | on-demand | Isolated developer experience worker | [test-developer-onboarding](skills/devrel/df-test-developer-onboarding/SKILL.md) |

## Team playbooks

Read the [coordination contract](docs/team.md) before implementing an adapter. The playbooks define decisions and outcomes. They do not provision accounts or run Temporal. A suggested follow-up requires new authorization and an appropriate visibility check.

| Playbook | Lead | Trigger |
|---|---|---|
| [adoption](workflows/adoption.json) | customer-success | Authorized onboarding or an adoption check needs field evidence. |
| [ai-quality](workflows/ai-quality.json) | ai-evaluator | A proposed model or pipeline change needs a matched comparison. |
| [commercial](workflows/commercial.json) | cro | A nonstandard price, promise, service level or contract is requested. |
| [communications](workflows/communications.json) | marketing | An owner requests documentation or a release message. |
| [data-use](workflows/data-use.json) | privacy | A proposed data use changes purpose, destination or retention. |
| [delivery](workflows/delivery.json) | product-engineer | An approved-scope candidate needs implementation and independent verification. |
| [developer-experience](workflows/developer-experience.json) | devrel | A released integration requires a reproducible quickstart. |
| [discovery](workflows/discovery.json) | pm | A proposal needs evidence before committing to a change. |
| [field-engagement](workflows/field-engagement.json) | fde | A practitioner and owner authorize work on a difficult real-world task. |
| [field](workflows/field.json) | fde | A user reports environment-specific behavior. |
| [follow-up](workflows/follow-up.json) | chief-of-staff | A request is overdue or an owner wants a status digest. |
| [forecast](workflows/forecast.json) | revops | Owner requests an internal commercial pipeline review. |
| [incident](workflows/incident.json) | sre | An alert or report indicates active service impact. |
| [launch](workflows/launch.json) | cmo | A verified release needs a targeted market launch. |
| [partnership](workflows/partnership.json) | partnerships | A proposed partnership has technical or data-sharing implications. |
| [release](workflows/release.json) | release | A merged revision is considered for rollout. |
| [retention](workflows/retention.json) | customer-success | A permitted usage change or account review needs triage. |
| [risk](workflows/risk.json) | security | A planned change touches permissions, personal data or shared infrastructure. |
| [sales](workflows/sales.json) | sales | Owner requests qualification of one permitted account inquiry. |
| [strategy](workflows/strategy.json) | cpo | Owner asks which investment to displace or fund. |
| [technology](workflows/technology.json) | cto | A shared platform choice affects multiple products or recovery. |
| [upstream](workflows/upstream.json) | upstream-maintainer | An owner nominates an upstream project or maintainer request. |

## Validate and extend

Run `python3 -B -m unittest discover -s tests -v` with Python 3.10 or later. The tests use the standard library and check catalog consistency, Markdown conventions, graph reachability, skill ownership and example paths. They do not simulate model judgment or prove enforcement.

To contribute, add a task-specific `skills/<persona>/df-<action>/SKILL.md`, register it in the catalog and table, then reference it in a playbook with explicit success and failure behavior. Preserve existing names. Version changed graphs before consumers pin them. Keep credentials, runtime configuration, customer records and evaluation answers outside the skills tree.

[MIT license](LICENSE)
