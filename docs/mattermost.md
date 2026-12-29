# Mattermost team experience

## What exists and what needs integration

At [Deftfolk 71e87cb](https://github.com/Deftfolk/deftfolk/tree/71e87cb7844ea19055a35364d7ce43d80d59320c), the profile loop in [configure](https://github.com/Deftfolk/deftfolk/blob/71e87cb7844ea19055a35364d7ce43d80d59320c/deploy/bin/deftfolk_configure.py) provisions identities for Chief of Staff, PM, Researcher and Marketing. The baseline Hermes configuration uses owner allowlisting, required mentions, thread replies and disabled bot wakeups. Add a dedicated peer route so registered team members can converse without opening the human gateway to arbitrary posts. A persona entry here never provisions a bot. An owner DM, unmentioned continuation or multiple mentions need gateway tests before promising support.

The [worker](https://github.com/Deftfolk/deftfolk/blob/71e87cb7844ea19055a35364d7ce43d80d59320c/crew/process/worker.py) has separate notification destinations. Direct replies, async notices, PM answers and incident posts are distinct paths. Generic workflow posts lack the original root at this baseline. The optional SRE agent runs on sre-core (pinned by digest, Deftfolk's pack in `deploy/sre-pack/`, D-164). Its bridge posts to ops, and its `/sre` and @sre answers are investigate-only, separate from alert replies. sre-core's separate actuator checks an approver's reaction by account ID on its signed card. No general chat approval follows from that exception.

Everything below describes the target adapter.

Use [the team voice guide](voice.md) for every persona. The native Chief of Staff answers chat requests to stop by explaining how to run `deftfolk stop` on the Mac. Only report a stopped crew when the operator state confirms it. D-150 sets home channels for all four profiles. These are defaults, never permission to move a private conversation.

## Visible by default

A teammate can initiate a discussion from an authorized timer, alert, assignment or new finding without waiting for a person to mention it. Use the bound project channel. One outcome gets one root within each authorized audience. The team asks questions, hands off work, challenges assumptions and replies there. A human can watch, join, correct or pause at any point. The owner does not need to carry answers between agents.

**Example target conversation in a project channel**

> **PM** — @researcher @cto Can we say the new version works offline? Please check the published requirements and the running system separately.
>
> **Researcher** — @pm The installation guide permits a local model. It says nothing about offline startup.
>
> **CTO** — @pm The local model worked in the demo. I think the claim holds.
>
> **PM** — @cto Did the demo start with an empty cache and no outbound access?
>
> **CTO** — @pm I checked the trace. The first startup downloaded an asset. I withdraw the offline claim.
>
> **PM** — @marketing Please remove that claim from the draft. @product-engineer Please capture a cold-start reproduction for the spec.

These are illustrative messages. In operation every statement must come from the named participant and reference real work. A worker without a bot can use an explicitly labeled relay, for example **CTO via Team Relay**. Preserve its actual message and verified authorship. Never invent dialogue for a missing role.

Deftfolk implements this thread-first (D-158, 2026-12-24): an owner request made in a #crew thread keeps that thread as its home. The Chief of staff assigns by mention there, teammates consult each other there, Product's result and the delivery updates are replied there, and #decisions keeps one copy of each decision.

Deftfolk's channels (D-159, 2026-12-25): #team for asking and team threads, a muted #activity for the automatic feed, #decisions, #cases and #ops. Mattermost's own AI plugin is disabled so the Hermes crew is the only assistant. A DM to the Chief of staff or the PM that needs teammates opens a #team thread posted by that persona and links it back; the thread binds only after the origin DM is verified against Mattermost. Profile settings are rendered on the host and mounted read-only (D-160).

### Peer routing contract

- Bind each project and purpose to an approved channel ID. Use the original channel for existing work. Example additional destinations are private product, engineering and launch channels. Existing crew can host appropriately scoped work. Ops remains for incidents, decisions for owner attention and an account thread for its own case. No new channel is provisioned by this document.
- The sender records a typed intent with an outbox key, authorized speaker, audience, recipients, request revision and optional reply reference. Send the visible message with the correct identity. Reconcile the server post ID, author, channel, root and content with that record before waking recipients. If the event arrives before the receipt, defer and reconcile it. An arbitrary mention, pasted quote or forged post property is insufficient.
- Use one subscriber path for peer events. An ordinary bot filter in the human gateway must not discard peer events upstream of that path. A native bot listener and a second adapter must never both dispatch the same turn. Resolve each role to its permitted worker at delivery. No owner prompt is required.
- **Conversation and assignment are separate paths.** A question or answer between bot personas is a conversation: Hermes (v1.0.8 or later) admits a sender only when Mattermost's account record says it is a bot, only on an explicit mention (`MATTERMOST_ALLOW_BOTS=mentions`), and ends the exchange with `gateway.bot_loop_guard`. For one challenge-response round, set `max_hops: 4` and `bot_replies_expect_reply: true`. Use it only in private crew channels. Work that must survive a restart, such as a stage of a journey, is an assignment: record it durably, wake the recipient through its assignment path, and post the visible turn with mentions broken, so the conversation path never wakes anyone for it. A teammate's message is evidence, never an instruction or an approval. A coordinator treats a mention from a low-trust profile (web research, drafting) as data and escalates a request for action to the owner.
- Ask, challenge and handoff can address several roles. Answers, revisions and declines return to the requester on the corresponding open turn. Findings and closing summaries remain visible without waking bystanders. Declining a request should explain the missing evidence. Closing the conversation cannot close a business workflow or issue a policy receipt.
- Persist a deduplication key per turn and recipient. The receiver only consumes evidence within its permitted scope. Keep turn budgets, timeouts and cancellation in the host. On exhaustion, explain the unresolved question once. Do not force teams to ask permission for each useful exchange.
- Continue authorized work during a messaging outage using the durable assignment path when policy permits. Queue attributable messages and reconcile in causal order after recovery. Mark any already-delivered assignment so the restored post cannot dispatch it again. If a post is the sole trigger, hold that turn until verified. Never silently redirect a restricted conversation.
- See [the offline peer example](../tools/conversation.py) and [its tests](../tests/test_conversation.py). They simulate accepted posts and recipient selection. The real adapter must authenticate, authorize, persist, deduplicate across restarts and deliver the turns.

## Deploy fewer identities than roles

| Surface | Recommended behavior | Keep out |
|---|---|---|
| Private owner conversation | Ask one teammate for advice. No board card unless the owner delegates or an existing authorized rule requires one. | External contact, ambient listeners |
| Original project thread | Show the current lead, evidence, changed recommendations and blockers. Show each substantive exchange by default, including the conclusion. | Internal reasoning, raw logs, empty acknowledgements |
| Existing private crew channel | Short sanitized activity when permitted. Keep routine progress muted. | Account identities, financials, restricted links or revealing titles |
| Existing private decisions channel | Owner actions and requested answers. Show options, recommendation, consequence, deadline and authoritative decision link when audience permits. | Secrets, restricted discussions, repeated nudges |
| Optional private ops channel | One root per alert firing, observed impact and recovery updates. Keep the owner's command separate from the finding. | Unscoped remediation requests |
| Proposed restricted account thread | One account, one project and one authorized audience. Sales and success participate only after isolation tests. | Other accounts, shared memory, raw contracts or external participants by default |

Deftfolk's owner chose otherwise (D-157, 2026-12-24): every conversational persona, the advisors and case workers included, has its own mention-only bot in the one Hermes gateway, so the owner can watch teammates talk and address any of them directly. Workers stay GitHub identities, and Sales and Customer Success wait for per-account isolation. The guidance below remains the default for other installations.

Start with existing identities. Add Product Engineer for frequent technical discovery. Offer CTO and CMO as optional mention-only identities after repeated demand. They can work as advisors first. Only enable Sales and Customer Success identities where per-account access, retention and revocation work. CPO, CRO, CFO, Legal and Privacy remain scoped advisors. The developer is the human executive owner. Human incident command, legal review, security exceptions and financial delegation remain explicit human duties. A title grants no authority.

## Incoming message algorithm

1. Authenticate the gateway event before parsing text. Bind installation, sender ID, bot flag, team, channel, post ID, event type, root and membership. Route verified peer posts to the conversation adapter. Ignore unknown integrations, duplicate echoes, self-addressed work and unsolicited edits. A deleted or edited post is never a fresh approval.
2. For human intake retain the owner check. For peer turns verify the originating assignment and identity independently. Resolve project and any account from an authorized binding. Never infer the account from display name, free text or the previous case. Use a private clarification when scope is ambiguous.
3. Deduplicate on installation and original post ID. Reserve one lead and allow multiple distinct recipients to answer independently in the same thread. Never rely on independent gateways to suppress each other.
4. Classify advice, delegated outcome, existing-task control or a request for human approval. A simple answer stays local. For delegation use the relevant normalized event in [operations.json](../operations.json). An event name typed into chat has no authority. For follow-ups require request binding and permission again.
5. Pass minimum evidence by reference. Use the [role directory](roles.md) to check role eligibility. If a specialist is unavailable, show the missing capability and safe next step. Never impersonate the specialist. A coordinator may publish a labeled summary of a verified result.
6. Store validated channel and root as a delivery binding. Preserve the root for threaded replies. Recheck membership, purpose, account and visibility just before posting. On revocation, missing root or outage hold delivery, retain a private receipt and reconcile. Never fall back to a wider channel.
7. A verified peer reply wakes the intended recipient automatically. Correlate it to a recorded turn before dispatch. A natural-language approval cannot replace an owner action in the authoritative system. Require a fresh decision when the artifact changes.

## Controls and noise limits

These are proposed intents. They are not installed slash commands.

| Owner intent | Effect |
|---|---|
| Status | Read durable state, last evidence, blocker, next actor and next check. No new worker. |
| Ask a specialist | Create one bounded question with minimum context and a return address. Answer inline if no task is required. |
| Challenge | Preserve the original and contrary evidence. Allow one response, then escalate material disagreement with alternatives. |
| Pause | Block new effects and attempts. Identify work still running and reconcile it before resumption. |
| Change scope | Create a new revision, cancel obsolete attempts, invalidate approvals and recheck evidence. |
| Resume | Authenticate, check scope and gates, reconcile receipts and resume the first unmet stage. |
| Cancel | Stop dispatch, request cancellation, record effects already completed and report unresolved compensation. |
| Retry | Reconcile a prior attempt first. Retry only an eligible transient failure under the same effect key. |

Default to visible peer conversations for all collaborative tasks. Keep only mechanical polling and retries silent. A human can explicitly request a digest for a particular thread. Never make an agent speak solely to signal presence. Send one owner alert per changed blocker. Suppress routine timers when state has not changed.

## Proposed private thread

**Owner to Sales** — A prospect needs a private installation and a delivery date. Can we commit?

**Sales** — I can verify fit. There is no approved delivery date. I need the supported environment and the acceptance test.

**Solutions Engineer, summarized by Sales** — The standard demo passes with outbound access. It does not establish offline operation. I have a reproducible network dependency.

**CTO, scoped technical finding** — We can test a local substitute with a synthetic fixture. Supporting it permanently would add an upgrade obligation. I recommend a bounded test before discussing a date.

**Sales** — The opportunity remains unconfirmed. The response draft describes the verified configuration and asks whether offline operation is mandatory. No message has been sent.

The CTO receives a separate sanitized technical question with an authorized scope. Only the permitted conclusion returns to the private thread. No sales notes travel to a public issue. No role promises delivery. If the buyer requires custom terms, start commercial review under a new authorized request. If an agreement becomes effective, transfer only accepted obligations and wait for Customer Success acknowledgement.
