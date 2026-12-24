# Deftfolk skill routing

For a Deftfolk runtime integration, read [the Claude Code assignment](docs/CLAUDE-CODE.md) first and respect the user’s requested scope. For a readiness review, start with [the audit](docs/readiness.md). Running a preview does not authorize a live action.

Before implementing a journey, read only `journeys/<workflow>.md` and its matching graph. For cross-workflow delivery start with `journeys/walkthrough.md`. See [the index](journeys/README.md) when unsure. Treat these as synthetic acceptance fixtures. Build fake-transport tests for the normal and changed-evidence paths. Assert outcomes, actors and visibility, never hard-code dialogue or feed expected answers to workers. Verify live behavior separately.

For Mattermost output apply [the voice guide](docs/voice.md). For practitioner-led engagements read [field engineering](docs/field-engineering.md).

For integration work run `python3 tools/pick.py --list` only if the topic is unclear. Load one guide with `python3 tools/pick.py TOPIC --repo PATH_TO_DEFTFOLK`. Examples are `mattermost-thread`, `holmesgpt`, `temporal` and `gh-aw`. Add one explicit persona skill such as `df-triage-impact` only for role-specific judgment. Follow the target checkout's instructions and inspect the named symbols first. If a source changed, compare just those contracts before relying on the guide.

Avoid bulk-reading catalogs, logs and skill trees. Use fixtures, keep production credentials out of context and report skipped checks. This pack grants no execution authority.

For edits here keep Markdown canonical, update the README and routing metadata, and run `python3 -B -m unittest discover -s tests -v`. Only refresh mapped hashes after reviewing the source change.

For team decisions start with `python3 tools/plan.py WORKFLOW STAGE --body` here. For example, `python3 tools/plan.py sales qualify --outcome evaluate --body` shows only the receiving specialist's task. A gate preview requires independently verified evidence. Never treat the preview as permission. For adapter development choose `team-intake` or `team-transitions` with the source check above.

For autonomous team conversations select `peer-dialogue`. Show meaningful agent-to-agent exchanges in the relevant Mattermost thread by default. A valid teammate question or reply can wake its intended recipients without a human relay. Keep approval authority separate.
