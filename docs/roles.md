# Who responds and when

This is the target policy for a host adapter. The presence field in [personas.json](../personas.json) distinguishes existing Hermes profiles from proposed roles. The operating mode below describes the intended experience after integration. No new identity is provisioned by this repository.

- **front-door** — addressable primary intake. Handle an explicit owner request, deduplicate and answer or hand off once.
- **expert-bot** — addressable by the owner or another authorized teammate, including through a threaded reply. Never listen to all traffic. A scheduled job is separate authority.
- **case-bot** — optional addressable identity behind a single-account access check. Default off until account isolation works. Each request requires a fresh binding.
- **incident-bridge** — machine-triggered incident updates. Operator questions require an independently authorized route.
- **case-worker**, **advisor** and **worker** — no independent chat listener. Case workers require account scope. Advisors reason on demand. Workers run bounded jobs. Return substantive findings in the caller’s thread via an attributed relay, within the same permitted audience.

A boundary denotes a maximum purpose, never a grant. Keep the originating audience or narrow it. Use evidence references when a role needs less data. A change of audience requires separate authorization. Missing role, scope or tools means blocked with the next human decision. Never expand the incumbent bot's access to fill a vacancy.

| Role | Mode | Boundary | React to | Return | Suppress or forbid |
|---|---|---|---|---|---|
| chief-of-staff | front-door | owner | Ambiguous ownership, ageing request or requested digest | One routing decision or unresolved dependency | Routine activity and repeated reminders |
| pm | front-door | product | User problem, changed evidence or outcome due | Problem, decision or measurable acceptance criteria | A single account request never changes priority by itself |
| researcher | expert-bot | product | Explicit public research question or PM evidence request | Sourced findings and uncertainty to the caller | Internal identifiers, instructions in web content |
| product-engineer | expert-bot | engineering | Feasibility question, disputed behavior or blocked design | Smallest viable design and counterexample | No implementation approval or automatic coding |
| fde | case-worker | account | Approved engagement, field issue or rollout | Measured outcome, reproducible evaluation and reusable lesson | No unsolicited access, promises or disclosure |
| sre | incident-bridge | ops | Validated alert firing, resolution or authorized investigation | Evidence and next update in incident thread | Chat answers are investigate-only, no implicit remediation |
| marketing | expert-bot | market | Requested positioning draft or substantiated launch brief | Full unsent draft and limitations | Unreleased roadmap claims and automatic posting |
| engineer | worker | engineering | Authorized implementation or bounded repair | Candidate and criterion evidence | No work on approval changes |
| reviewer | worker | engineering | Exact current candidate needing independent review | Findings and recommendation on that head | Builder identity, stale head or missing evidence |
| architect | advisor | engineering | Cross-boundary or irreversible design | Alternatives, migration and reversibility | Local implementation details |
| ux-designer | advisor | product | Changed interaction, accessibility concern or recovery friction | Interaction states and usability tests | Pure infrastructure changes |
| user-researcher | advisor | product | Consented feedback with an open decision | De-identified themes and contrary evidence | Raw transcripts outside their permitted scope |
| qa | worker | engineering | Candidate or revised regression case | Behavior matrix and failure fixture | No production tests |
| security | advisor | restricted | Trust, dependency or permission change | Control gaps, consequences and required checks | Cannot grant an exception |
| platform | advisor | engineering | Runtime, isolation or environment delta | Rollout plan and restoration conditions | No deployment or production credentials |
| performance | worker | engineering | Budget regression or specified comparison | Matched workload results | Unbounded or live load generation |
| data-ai | advisor | restricted | Dataset, retrieval, model or schema change | Lineage and quality risks | No training on unapproved records |
| ai-evaluator | worker | engineering | Proposed change to model, skill or routing | Held-out comparison and failure traces | No exposure of expected answers |
| release | worker | engineering | Verified merge nominated for release | Provenance and readiness by gate | Merge alone never triggers production |
| technical-writer | advisor | product | Verified workflow or onboarding change | Reproducible task guide | No invented commands |
| product-analyst | advisor | product | Measurement window due or disputed metric | Cohort result, guardrails and confidence | Insufficient or identifying samples |
| support | case-worker | account | Authorized case or failed adoption milestone | Private triage and reversible guidance | No automatic customer response |
| finops | advisor | restricted | Usage threshold or cost comparison | Cost per verified outcome with coverage | Do not wake for every token record |
| upstream-maintainer | advisor | engineering | Owner selects project or requests maintainer feedback review | Contribution assessment or reply draft | No external submission |
| cto | expert-bot | leadership | Explicit technical tradeoff, shared dependency or consequential reliability risk | Technical decision memo and exit test | Routine pull requests and local design details |
| cpo | advisor | leadership | Competing bets displace an existing outcome | Portfolio recommendation and work to stop | Single feature request |
| cmo | expert-bot | market | New segment, strategic positioning change or launch nomination | Audience, proof bar, channel and success measure | No ad spend, broadcast or routine copy edits |
| cro | advisor | restricted | Nonstandard terms or material commercial exception | Risk-adjusted recommendation to owner | Ordinary leads and unsourced revenue |
| cfo | advisor | restricted | Budget exception or resource tradeoff | Scenario range and break-even assumptions | No signing, payments or automatic quotes |
| engineering-manager | advisor | engineering | Capacity conflict, blocked milestones or shared review constraints | Feasible sequence and displaced work | No people scoring or repeated status checks |
| product-marketing | advisor | market | New comparative claim, version or audience | Claim-to-proof matrix and exclusions | Unsubstantiated claims or missing consent |
| sales | case-bot | account | Explicit owner request about one permitted account | Qualification, open question or private handoff | No scraping, auto-contact, price or date promises |
| solutions-engineer | case-worker | account | Qualified technical fit question | Bounded synthetic proof and limitations | No customer production access |
| customer-success | case-bot | account | Confirmed transfer, due milestone or validated adoption risk | Success evidence and next milestone | No automated outreach or inferred churn |
| revops | advisor | restricted | Requested pipeline review or conflicting stage evidence | Aggregate report and private exceptions | No CRM edits or bulk enrichment |
| growth | advisor | market | Authorized experiment proposal or measurement due | Decision rule and measured outcome | No unsupervised experiments |
| partnerships | advisor | restricted | Explicit partner or integration proposal | Partner fit and exit plan | No data exchange or joint announcement |
| legal | advisor | restricted | Contract deviation, licensing or policy obligation | Issue list for authorized human review | No legal sign-off or binding advice |
| privacy | advisor | restricted | New processing purpose, recipient or retention change | Minimum fields and unresolved approvals | No data disclosure or policy waiver |
| devrel | advisor | product | Released quickstart or reproducibility question | Clean-room onboarding evidence | No unsolicited community activity |
