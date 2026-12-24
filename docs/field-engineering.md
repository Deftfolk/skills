# Forward deployed engineering

[OpenAI’s account of forward deployed engineering](https://openai.com/index/forward-deployed-engineering-means/) describes work alongside practitioners, testing against real constraints and feeding what is learned back into product development and model evaluation. This is Deftfolk’s proposed adaptation. The article is one organization’s example. It sets no performance guarantee or permissions for this system.

Use [field engagement](../journeys/field-engagement.md) when the outcome is clear enough to investigate but the right solution is unknown. Use [field investigation](../journeys/field.md) for a known symptom. An FDE owns the technical outcome through adoption and can build a scoped working solution. Resolving tickets is only one part of the role.

| Decision | Who does what |
|---|---|
| What needs to change? | A practitioner shows the task, exceptions and cost of mistakes. FDE observes and proposes an evaluation. PM checks whether the issue is broader. |
| Can today's tools do it? | FDE assembles the smallest approved trial. A solutions engineer may supply a demo. FDE tests actual work including failure recovery and the human fallback. |
| Why did it fail? | Check input quality, access, retrieval, tooling, workflow and evaluation labels before attributing a model limitation. AI Evaluation independently checks reproducible failures. Deftfolk's web Researcher is not a model research team. |
| Who builds and ships? | FDE can prototype in an approved isolated environment. Product engineering owns durable product changes through the existing authorization, independent review and deployment controls. |
| Can the team use it without us? | FDE verifies field outcomes over an agreed period. Customer Success monitors continued use. PM assesses reusable changes. Test with a second authorized setting before claiming replication. |

For a model limitation, record the smallest permitted example, expected and actual result, allowed context, version, recurrence and disagreement between reviewers. Keep expected answers outside worker inputs. Return unresolved findings to the authorized evaluation owner. Sending information to an outside provider requires separate permission.

For each engagement record baseline, target, error tolerance, effort, cost, who judged ambiguous cases, what was observed, what remains unmeasured and which custom work could be removed. The account is the privacy boundary. The general lesson may travel only after explicit authorization and redaction. A customer statement, example fixture or architectural guess is never evidence of deployment.
