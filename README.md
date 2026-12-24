# Deftfolk Skills

Portable instructions for an AI team working across product discovery, engineering, field deployments and operations. Start with one persona and add a specialist only when their evidence can change the decision.

**Example.** A user reports duplicate imports. Support checks for a known issue. The field engineer reproduces the retry with synthetic data. The product engineer checks whether identical content might be intentional. The PM writes criteria for both cases. An authorized builder implements the change and an independent reviewer checks it. The field engineer verifies the original journey after deployment. A configuration fix can skip the entire build path.

## Use one skill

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
