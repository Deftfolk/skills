# One request, three workflows, two private threads

Synthetic acceptance scenario for the adapter. The relative times below describe event order, not service guarantees. Names, IDs and measurements are fixtures. No live action is authorized.

**Owner in the private case thread** — “At one installation an import runs twice after reconnecting. Find the cause, propose a fix and verify it. You can use the sanitized reproduction.”

The owner leaves. The host authenticates the request and creates a permitted case record. That record admits [field](field.md). Keep the FDE accountable until the original journey is verified. Use a distinct engineering thread for a sanitized work item. Reuse the authorized case root for replies, including after restarts. Maintain a private mapping between the two roots. Do not mirror private messages or disclose the account through a link title.

## 1. While the owner is away

**Case thread C** · Support asks FDE to reproduce the failure. FDE tests a repeated operation ID and two intentional operations containing identical data. One repeated ID causes duplicate state. Two intentional IDs should still produce two records.

**Engineering thread E** · The authorized relay posts only the approved synthetic fixture and expected behavior.

> **Product Engineer** — A content hash would remove duplicates. Would it also discard a legitimate second import?
>
> **FDE** — Yes. The control uses two distinct operation IDs with the same content. Both must survive.
>
> **Product Engineer** — I withdraw the hash proposal. Use operation identity and test simultaneous retries.
>
> **PM** — Spec 17 covers replay, legitimate repeats and concurrency. The owner can review the proposed scope now.

The adapter persists the turn receipts, evidence and spec revision. No owner prompt is needed between these turns. Hold the field parent at `delivery`. A missing permission for the sanitized transfer instead leaves the case blocked with one private clarification.

## 2. The first human decision

The owner receives one authorized decision link. “Spec 17 is ready. Approve this revision to start implementation.” An owner message saying “looks good” does not start a worker. The authorized GitHub action, fresh approval and dependency checks allow [delivery](delivery.md) to begin. If approval is revoked, no builder starts.

**Engineering thread E** · The builder posts a candidate reference. QA and review findings are attributed to their actual workers. The reviewer reproduces a concurrent failure. The builder repairs it under existing scope and a fresh review checks the new revision. A new requirement would return to the owner.

**Failure injection** · Kill the worker after the first candidate is created and before the receipt is stored. On recovery reconcile the existing candidate. Expect one candidate for that attempt, a distinct authorized repair revision, and no duplicated notification.

## 3. The owner returns the next day

**Owner** — “What happened while I was gone?”

**Chief of Staff** — “The reviewer found a race on A. B passed the repeat and concurrency checks. You have one merge decision. The installation has not been verified.”

Status reads current receipts. It must not reopen discovery, rerun the builder or ask the owner to copy messages. A stale head invalidates the recommendation.

Owner merges B and separately nominates the release. [Release](release.md) checks provenance. An authorized operator deploys the exact artifact. No automatic deployment is implied by merge. If the parent receives only a merge result it returns `!pending-deployment`. A later deployment needs an authorized correlated verification run. A terminal graph is never silently advanced.

## 4. Back at the original case

A deployment receipt bound to the intended artifact and environment can satisfy the waiting field gate. The FDE repeats both cases with consent. If access has expired, verification remains pending even when release monitoring is healthy.

> **FDE** — One retry now gives one record. Two intentional imports still give two. I verified both on the installed build.
>
> **PM** — The original acceptance conditions hold. The case report includes the build and redacted evidence.

Only now show verified. A failure reopens the case with fresh evidence. No customer message is sent automatically.

## Negative controls

- **No work** — “What is an operation ID?” receives one answer. No new card, workflow or specialist conversation.
- **Configuration only** — A reversible setting resolves the symptom. Follow the field workaround and confirmation stages. No code issue or PR.
- **Human intervention** — Pause after the spec, change the scope and resume. Retain the original thread, increment the revision and reject delayed replies for the old scope.
- **Messaging outage** — Reconcile durable receipts and replay undelivered turns in causal order after recovery. Never wake a worker twice for the same turn or move case details into a wider channel.
- **Missing expert** — Return one capability gap with an accountable lead. Never fabricate a teammate's answer.
