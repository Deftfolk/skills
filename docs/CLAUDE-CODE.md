# Claude Code assignment — implement the autonomous team journey

Use [Deftfolk/skills](https://github.com/Deftfolk/skills) as the reviewed behavior specification and [Deftfolk/deftfolk](https://github.com/Deftfolk/deftfolk) as the runtime. Follow the user's scope. This assignment supplies implementation guidance, never additional permissions. If asked to audit, return findings only. If asked to build, implement and test the smallest missing end-to-end behavior in the target checkout.

## Start with a real outcome

Read [the walkthrough](../journeys/walkthrough.md) first for a cross-functional task. The owner describes a problem once, leaves and returns to verifiable progress. Agents initiate discussions, delegate, answer, challenge assumptions and change decisions when evidence changes. The owner sees meaningful conversation in the relevant Mattermost threads without carrying messages between agents.

For a narrower task choose one [journey](../journeys/README.md), its matching workflow and one integration guide. Use the task's explicit constraints. A simple question can end with one answer. Skip irrelevant roles. Treat conversations as examples of observable behavior. Never hard-code the dialogue, invent participants, replay a script as model work or pass the expected answers to a worker.

## Establish the baseline before editing

Assume sibling checkouts only for these examples. Run from the runtime root, adjusting the skills path if needed.

```sh
git status --short --branch
git rev-parse HEAD
git -C ../skills rev-parse HEAD
python3 ../skills/tools/pick.py peer-dialogue --repo .
python3 ../skills/tools/plan.py field technical --body
```

Read the target's AGENTS.md and required references. Run its required baseline checks, including make check where required. Inspect only the relevant code paths. Record which behavior exists, which is missing and which requires live verification. If the selector reports changed files, compare those contracts first. Never update hashes to hide drift. The guides were reviewed against Deftfolk 71e87cb. A role in a graph does not establish a deployed account, a tool grant or an available model. [deftfolk.json](../deftfolk.json) records which actor fulfils each stage in Deftfolk today, which stages wait for later and the known gaps. Build against it, and change it in the same pull request as the behaviour.

For user-facing output apply [the voice guide](voice.md) and inspect the rendered message. For an open-ended field engagement use [the FDE scope](field-engineering.md) and [the engagement journey](../journeys/field-engagement.md). An existing incident or reproduced defect still uses its shorter path. Preserve D-149 design routing and D-150 credential boundaries. Never claim the current crew stops from chat.

## First build when no narrower task is specified

1. Start with one authorized private case and a sanitized fixture. Use [field](../journeys/field.md) through the technical recommendation. Prove one specialist asks another a real question, gets an answer and changes a recommendation without an owner relay. If the needed FDE or Product Engineer profile is absent, use explicitly labeled test doubles at the adapter boundary. Report the missing mapping. Never claim the identity exists live.
2. Reuse existing intake, board and notification paths. Add the smallest missing adapter behind a reversible switch. Preserve existing human access checks. Verify peer origin, assignment, account, root and revision. Deliver each substantive turn visibly in the correct conversation. Use the actual sender or an attributed relay. See [Mattermost](mattermost.md). Mechanical retries stay quiet.
3. Test duplicate delivery, a lost acknowledgement and a restart using fake transports. Capture receipts and reconcile before retrying. A second account must never receive a message or task. A stale revision cannot authorize work. Reserve enough turn budget for outstanding answers. No agent, owner restatement or implicit approval should be needed to deliver a valid peer reply.
4. Change the fixture. Distinct operation IDs with identical content must remain valid. Without a stable discriminator, require uncertainty and a request for missing evidence. A configuration-only issue must avoid engineering delivery. Do not infer a result from a complete table alone.
5. Continue through [delivery](../journeys/delivery.md) and [release](../journeys/release.md) only as the assignment requires. Show independent review on the exact head and the distinction between merged, deployed and verified in the original environment. Follow [the Temporal contract](temporal.md) for durable waits and recovery. Keep the existing native workflows where they suffice. Capture previous histories before changing durable commands and test replay. Never perform filesystem reads or model calls inside workflow replay.
6. Pin one version of the workflow and graph digest per run. Keep role, eligibility and approval checks in trusted host code. The local preview tools accept simulated evidence. Do not deploy them as an authorization service. Owner gates, independent review, operational policy and external communication boundaries remain in force.

## Evidence required before reporting success

- Run focused failure cases first, then the target suite and the skills suite from their respective roots. Report passes, skips, missing dependencies and the exact revision tested.
- Demonstrate causality with two different inputs. Show real observed worker results only where model execution was authorized. Keep fixtures and live observations separate.
- Show a redacted trace of thread, request revision, sender, receiver, duplicate suppression, authoritative receipts, blocked decisions and final outcome. Compare human relays, interruptions and measured cost with a single worker if data exists.
- Report the remaining gaps, changed files and rollback procedure. Do not make a release, provision bots, message real users or spend money without independent authorization.

Read [the adversarial audit](readiness.md) for limits on the evidence. A green graph test establishes internal consistency only.
