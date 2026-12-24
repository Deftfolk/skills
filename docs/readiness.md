# Adversarial readiness audit

**Decision — give Claude Code this pack for a scoped offline implementation. Do not use it as evidence that the team can operate unattended in production.** Start with [the assignment](CLAUDE-CODE.md). The user must explicitly point a runtime session to that file when the skills checkout is a sibling. Installing selected skills alone does not load this brief.

## What was examined

On 24 December 2026 the starting skills revision was [e2c0116](https://github.com/Deftfolk/skills/tree/e2c0116b0ebfb7f414bed71f8a691dc1a31b6cf7). The reviewed runtime is [71e87cb](https://github.com/Deftfolk/deftfolk/tree/71e87cb7844ea19055a35364d7ce43d80d59320c). The audit exercised the pack with synthetic inputs, compared tracked contracts and ran the runtime's local suite. No production change, live conversation, paid inference or customer access was used.

The original 20 tests passed when explicitly discovered under tests. Seven additional adversarial test methods exposed 16 failed assertions and one error across their cases before corrections. These are defects in the examples and checks. They do not establish that a deployed service suffered the same failures.

## Findings and corrections

| Priority | Observation | What changed |
|---|---|---|
| High | A conversational turn with missing account or request identity could wake a recipient if both copies matched. | Shared validation requires a complete scope, positive integer revision and account binding for account work. |
| High | Text such as "false" was truthy for simulated verification flags. Empty reference values also passed an input check. | Explicit boolean checks and evidence format checks now reject those fixtures. Trusted host verification is still essential. |
| High | A question could consume the last available turn and prevent its answer. | Reserve one return wake per outstanding recipient and escalate before overcommitting. |
| High | Sixteen tracked files had changed since 16067ce. Old instructions missed native risk routing and home-channel requirements. | Compared D-149 and D-150 with source and tests, revised guides, and pinned 73 mapped files after the final review. See boundaries below. |
| Medium | The default test discovery command collected zero tests. Missing repo paths produced tracebacks. A persona-only request could suggest a source check took place. | Added discoverable packages, clear diagnostics and an explicit message when no integration mappings apply. |
| Medium | The working assignment was distributed across chat, skill files and workflow examples. | README and CLAUDE.md point to one assignment. Tests verify the local links. |
| Medium | The FDE examples emphasized incident handling. Status messages frequently described implementation details without explaining the impact. | Added [practitioner-led field engineering](field-engineering.md), a separate engagement playbook, role-specific steps and [plain-language guidance](voice.md). |

## Native contracts take precedence

- D-149 requires design discovery for risk signals and a compatibility test for relevant public interface changes. A generic graph's simple path cannot bypass this. Confirm the repository if multiple are connected. Practices drafts go to HQ for owner review. Existing release announcements stay with Marketing. Sales is a proposed role here.
- D-150 requires the correct home channel for bots with tokens. A configured home is not permission to publish private material there. Long notice fields still have character limits. Check the final rendered meaning, not just the source string.
- The worker has narrower mounts and still reads sensitive per-profile state. Read-only is not per-account isolation. Do not expose customer data on that basis.
- The human gateway still filters bot wakeups. The proposed peer adapter, human approval checks and durable receipts must be implemented and tested in the runtime. Chat cannot stop the native crew. Use the operator command and verify the resulting state.

- D-151 changed 13 mapped files during this audit. The new guides preserve the latest delivery situation and GitHub status rule, retry-safe PM intake and per-issue versus per-PR concurrency. A failed read never proves there is no work.

## Remaining release blockers

1. **No live harness proof.** The Claude Code executable was unavailable here. Verify plugin discovery, actual skill selection, behavior with conflicting evidence and token consumption in an authorized session. An offline package and a parsed header do not prove model behavior.
2. **No trusted boundary in the previews.** The tools trust host facts. Require authenticated identities, independent re-reads, current membership, graph pinning, a durable receipt store and replay-safe orchestration. The local event map can preview a source type. It cannot authorize one.
3. **No full journey proof.** Graph tests check paths, not message truth, production data isolation, recovery across processes or external effects. Demonstrate one complete field case with a fake transport, then in an authorized sandbox. Repeat with revoked access and a dropped response.
4. **No guarantee of perfect language or outcomes.** A practitioner must check a sample against source evidence and actual decisions. Test missing telemetry, contradictory sources, stale revisions, compact notices and a second deployment. Any unsupported success claim blocks promotion.

## Reproduce from the skills checkout

```sh
python3 -B -m unittest discover -s tests -v
python3 tools/pick.py --check-all --repo ../deftfolk
python3 tools/plan.py field-engagement trial --outcome model-gap
python3 tools/pick.py peer-dialogue --repo ../deftfolk --plugin
```

Run the runtime's required checks in its own reviewed checkout. On the reviewed baseline make check reported 758 discovered, 647 passed and 111 skipped. The skipped coverage remains unverified. A clean hash comparison covers the mapped files only. Do not carry this verdict forward to a later revision without rechecking.
