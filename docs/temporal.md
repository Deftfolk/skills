# Durable team handoffs

This is an implementation contract for Deftfolk. The JSON graphs and offline Python previews do not register a Temporal workflow. Their names are business journeys, not a list of new services to deploy.

## Reuse before adding a workflow

| Existing component | Keep responsibility here |
|---|---|
| OfficeWorkflow | Existing scans, reconciliation and child coordination. Keep deterministic dispatch limits and stop checks. |
| RequestWorkflow | Existing request ledger and board progress. Extend correlation only through versioned inputs. |
| DraftWorkflow | Existing HQ outbox and PR reconciliation. Keep private accounts and contracts out of this path. |
| DeliveryWorkflow | Approved engineering work, dependency holds, evidence, review and merge tracking. Never substitute a commercial signal for spec approval. |
| SupervisorWorkflow and ReminderWorkflow | Existing stall recovery and nudges. Reuse established retry and notification patterns, subject to the correct audience. |
| ContributionWorkflow | Upstream work and human publication boundary. |
| SRE bridge and actuator | These are sre-core's, pinned by digest, with its own Temporal flow (`sre_core/flow`) apart from the crew worker. A Temporal message there is never an approval: an activity re-checks it with the chat server. Correlate follow-up work without adding a second actuator. |

Use the existing board for short assignments. Only introduce a durable parent when an outcome must survive a restart, span multiple services, wait for a human or honor a deadline. A direct answer, a metric calculation or a simple draft rarely needs a new workflow type. For an additional parent, first test a single private, synthetic sales evaluation. Keep the existing engineering and SRE paths intact.

## Inputs and identities

- Normalize a verified event using [operations.json](../operations.json). Each entry lists playbook, trusted source kind and purpose boundary. Owner means authenticated owner intent. Record means a previously authorized fact read through an adapter. A timer is bound to an existing authorized request. An alert is verified by the existing incident service. None authorize a side effect on their own.
- Resolve project, opaque request ID, revision, permission scope and original audience before scheduling. Include an opaque account binding for account work. Keep raw customer names, messages, credentials and documents out of workflow IDs, search attributes, histories, exception strings and metrics. Use scoped references and obtain redacted content in activities.
- Pin the reviewed graph version, digest and allowed transitions for a run. Keep immutable definitions in a versioned workflow implementation or pass validated non-sensitive data as input. Never read the working tree, call a model, query a service, consult wall time or use uncontrolled randomness inside workflow code.
- Keep a single active outcome lead. Persist current stage, assignee, expected artifact revision, attempt, accepted event IDs, remaining work budget, due time, open child references, decision receipts, audience binding and pending notification keys. Distinguish a stage retry from a new business request.

## Transition protocol

1. **Admit** — check actor, purpose, project, account, stop state, visibility and remaining budget. Deduplicate the origin event and return the existing handle for a repeat. Do not call an LLM for a known event.
2. **Assign** — resolve every item in `requires` to a current trusted reference. Apply additional policy gates such as a privacy review when required. If a capability is unavailable block once. A role may decline with one reason and the missing input. The previous lead stays accountable until acceptance.
3. **Work** — run a scoped activity or a separately registered child. Set a deadline and a bounded retry policy for each class of work. Retry transient transport failures only. Heartbeat long-running activities and check cancellation. Human waits use durable timers and validated signals, never a worker sleeping or polling with a model.
4. **Verify** — bind a receipt to stage, attempt, project, audience, account, revision, artifact and expected actor. A signal is a hint to re-read authority. Confirm externally visible facts through an activity. A worker recommendation cannot satisfy a gate. Missing evidence, denial, outage and observed failure have different dispositions.
5. **Advance** — use only the exact outcome key in the current stage. Unknown outcomes remain blocked. Repeated receipts return the prior decision. For concurrent independent checks, join all required receipts on the same revision. Keep disagreements visible. A required control failure blocks the join.
6. **Return** — a terminal beginning with `!` ends this graph. Retain the outcome lead until a correlated handoff is acknowledged. Proposals beginning with `!route-` require a fresh authorized child intake. Never bounce automatically between two graphs. Keep a visited set, depth limit and shared deadline. A stale child result cannot overwrite a newer revision.
7. **Notify** — write a durable notice intent and reconcile with the remote receipt. Use a logical effect key bound to project, request, revision, stage, effect, destination and artifact. Keep the same key across retries. Persist a new key only for a genuinely new effect. Re-read after a lost response. If delivery cannot be established, hold for reconciliation. Never promise exactly-once external effects.

## Business receipts and ownership

| Returned state | Next responsibility |
|---|---|
| awaiting-agreement | Sales waits for independent confirmation of effective scope. No automatic CRM change or onboarding. |
| internal-position-only, standard-offer | Human decides whether to communicate. Neither is a signed agreement. |
| awaiting-implementation-approval | PM returns a spec reference. Only the normal trusted approval path admits delivery. |
| merged, pending-deployment | Release owner verifies the deployed artifact and environment. Field lead waits for observed behavior. |
| published | Communications owner confirms the authorized audience and revision. A launch still needs its success measurement. |
| pending-observation, needs-evidence, pending-review | Original lead names a verification owner and next check. No silent success. |
| needs-input, blocked, escalate, needs-owner | Ask once for the smallest missing decision with a source link inside the correct boundary. |
| reopen, cancelled, declined, deferred | Record the reason. New work needs an authorized revision or follow-up. |
| verified | Preserve the evidence and measurement window. A later recurrence opens a linked request. |

## Timers and failure handling

Use host policy for concrete durations. Reject unbounded jobs. For a synthetic test use two transient retries, one reminder, one escalation and one challenge-response round. Production limits inherit stricter existing budgets. An expired human decision never means yes. A stop blocks further new effects, including messages where native policy requires silence. Track outstanding external work and receipts. Reauthorize after resume. Preserve the native incident monitoring exception separately.

Before changing workflow commands, capture histories from the previous crew release as required by the target checkout. Use a compatible patch marker or a new-run boundary. Keep earlier graph versions available, bound event-history growth, and carry forward unconsumed signals and deduplication state during continue-as-new. Verify old histories, queue registration, restart after remote effect, outage during approval, concurrent scope change, recovery after a missed signal and cancellation while a worker is busy.

## Small implementation sequence

1. Observe current request-to-thread correlation using fake transports. Reuse the [thread guide](../integrations/df-mattermost-thread/SKILL.md). Add no new identities.
2. Prove intake and one private assignment with a simulated sales and solutions engineering pair. Assert one task on repeat and zero outbound contact. Use [contract.py](../tools/contract.py) only as a pure fixture oracle. It accepts host-supplied facts, performs no authentication and has no storage or side effects.
3. Add an external gate receipt fixture and a missed response. Test rejection of a stale account, revoked scope and edited artifact. Exercise replay and recovery. Verify one handoff and no double publication.
4. Enable only after a disposable integration run shows correct identity, permissions and recovery. Retain a per-route disable switch and drain earlier active runs safely. Compare human interventions and cost per verified outcome against the simpler single-worker approach.

## Peer conversations are work events

Use the [Mattermost peer route](mattermost.md#peer-routing-contract) for autonomous teammate dialogue. Preserve one business lead while independent specialists answer concurrently. Persist each turn, addressed roles, outstanding answers, channel binding and post receipt separately from business approvals. Bind the logical turn to a stable activity key per recipient. A post received twice must neither duplicate the visible reply nor repeat the assigned work.

Feed a validated receipt through a versioned signal or existing durable assignment path. Reconcile late or lost deliveries in an activity. A task can progress on trusted evidence without waiting for an owner to repeat a teammate's reply. A conversational answer can request another task. It cannot by itself certify completion, approve a merge, publish a draft or authorize an operational action. Keep the decision records in their owning services.

Test a worker restart after a post succeeds but before receipt persistence, a multi-recipient question, an answer without a fresh mention, a disputed answer, revoked channel membership, stop and resume, and an out-of-order replay after a chat outage.
