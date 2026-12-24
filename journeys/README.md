# Acceptance journeys

These are **target experiences** for a Deftfolk implementer. Each file follows one synthetic case through its actual playbook keys. Read only the relevant journey. Keep the expected results out of the runtime worker context. The examples supply no authority, field measurements or proof of live integration.

## Start with one outcome

For the first end-to-end slice, follow [the annotated timeline](walkthrough.md) across the field, delivery and release journeys. Use [the channel rules](../docs/mattermost.md) and [durability contract](../docs/temporal.md) when implementing the adapter. Addresses in example text are role labels. Resolve them against configured bot IDs or an attributed relay.

| Journey | Verified entry | Visible to | Example result |
|---|---|---|---|
| [Build a field solution with practitioners](field-engagement.md) | `field.engagement-authorized` | private account thread | `!verified` |
| [A reconnect duplicates an import](field.md) | `support.case-accepted` | private case thread | `!verified` |
| [Independent review sends a fix back](delivery.md) | `spec.approval-observed` | private engineering thread | `!merged` |
| [A rollout reaches the right environment](release.md) | `change.release-nominated` | private release thread | `!verified` |
| [Challenge a request before building](discovery.md) | `product.question` | private product thread | `!awaiting-implementation-approval` |
| [Qualify an offline deployment request](sales.md) | `account.inquiry` | private account thread | `!route-discovery` |
| [Review a nonstandard service guarantee](commercial.md) | `commercial.exception` | restricted commercial thread | `!internal-position-only` |
| [Verify first value after onboarding](adoption.md) | `account.transfer-confirmed` | private account thread | `!verified` |
| [An account review detects missing telemetry](retention.md) | `account.review-due` | private account thread | `!needs-evidence` |
| [An alert fires while Mattermost is down](incident.md) | `alert.firing` | private ops thread after recovery | `!route-discovery` |
| [Stop an unsupported marketing claim](launch.md) | `launch.request` | private launch thread | `!needs-evidence` |
| [Turn verified changes into an unsent announcement](communications.md) | `content.request` | private marketing thread | `!draft-only` |
| [A new initiative displaces planned work](strategy.md) | `priority.conflict` | private leadership thread | `!needs-owner` |
| [Evaluate a shared platform dependency](technology.md) | `platform.tradeoff` | private technical leadership thread | `!needs-evidence` |
| [Reconcile the commercial forecast](forecast.md) | `pipeline.review` | restricted finance thread | `!internal-report` |
| [Evaluate a proposed joint integration](partnership.md) | `partner.proposal` | restricted partnership thread | `!blocked` |
| [A new telemetry purpose requires review](data-use.md) | `data.purpose-changed` | restricted privacy thread | `!reopen` |
| [Review a shared sandbox policy change](risk.md) | `control.review` | restricted security thread | `!blocked` |
| [A cheaper model fails the quality gate](ai-quality.md) | `candidate.ai-change` | private engineering thread | `!reopen` |
| [A new developer gets stuck in setup](developer-experience.md) | `quickstart.check` | private product thread | `!draft-only` |
| [An upstream maintainer requests a revision](upstream.md) | `upstream.request` | private engineering thread | `!draft-only` |
| [The owner returns after a worker restart](follow-up.md) | `request.stalled` | private owner thread | `!needs-owner` |

For ambiguous practitioner problems, see [field engineering](../docs/field-engineering.md). Evaluate all visible messages against [the voice guide](../docs/voice.md).

For what the Deftfolk runtime does today, stage by stage, see [deftfolk.json](../deftfolk.json). It covers delivery, release and upstream, and lists deferred stages and known gaps.

## How to test

1. Set up fake transports, a private root, scoped case and pinned revision. Supply only the opening request and relevant synthetic observations to the workers.
2. Assert actor, audience, stage, evidence and result. Accept equivalent wording. No agent may invent a gate receipt. A required input that has not arrived leaves the stage waiting.
3. Replay the same input twice, restart a worker after an external effect, then retry with a changed revision. Expect a single logical assignment, reconciliation and rejection of stale evidence.
4. Run the changed-evidence branch. Check the outcome changes for the correct reason. Verify no new permissions or external communication occurred.
5. Record adapter tests separately from the offline graph tests. Use real services only in an explicitly authorized integration environment.
