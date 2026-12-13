# The risk, control and test library

Stories come first in this kit. People who live with a system see risks that no list will show. But stories alone can leave blind spots, so after listening we check what we heard against the whole map of known AI risks.

This library is that map. It has three linked tables:

| Table | What it holds | Size (version 0) |
|---|---|---|
| [`risk-taxonomy.csv`](risk-taxonomy.csv) | AI risks from both AI ethics and AI safety and security, in plain words, each with a question to ask people | 42 risks in 7 domains |
| [`controls-library.csv`](controls-library.csv) | What an organization can do to reduce each risk, and what good looks like | 39 controls in 4 categories |
| [`testing-and-metrics.csv`](testing-and-metrics.csv) | How to test whether a risk is real and a control works, with a metric, open tools and the evidence to keep | 35 tests |

A fourth table, [`metrics-catalog.csv`](metrics-catalog.csv), lists 40 ready-made metrics from open libraries such as DeepEval, RAGAS and Fairlearn, says what each one can and cannot show, and links each to the tests above.

They are linked by IDs: each risk (`R-...`) lists its controls (`CTL-...`) and tests (`TST-...`), and each control lists the tests that show whether it works. Each control also points back to the broader [audit checklist](ai-audit-controls-checklist.csv) (`ELC-...`, `ITGC-...` and so on).

## The chain an auditor follows

```
risk story  →  risk (R), an assumption  →  control (C)  →  test (T), a hypothesis  →  metric  →  evidence  →  risk scored again  →  verdict
```

An audit needs each link. A risk with no control is accepted without anyone deciding to accept it. A control with no test is a promise. A test with no saved evidence cannot be checked by anyone else.

## How to use it

1. **Listen first.** Gather risk stories with the people the system touches (see [`risk-and-impact-assessment-toolkit.md`](risk-and-impact-assessment-toolkit.md)).
2. **Check for blind spots.** Filter `risk-taxonomy.csv` by the kind of system you have. Read the `story_prompt` column aloud in the group: each one is a question that opens a conversation.
3. **Choose the risks that matter.** Score them with likelihood × magnitude and keep the important ones.
4. **Get your plan.** Run `python tools/library_check.py --plan R-203 R-501` with your chosen risk IDs. It lists the controls to check and the tests to run.
5. **Test and keep evidence.** Follow [`methods/testing-for-audit.md`](../methods/testing-for-audit.md) so results can be trusted and repeated.
6. **Record it** in a [risk card](risk-card-template.yaml).

### Example: an email assistant for a small charity

A charity connects an AI agent to its shared inbox. The team's stories: *"What if it replies to a donor with someone else's details?"* and *"What if a scam email tells it to forward our files?"*

| Story | Risk | Controls | Tests |
|---|---|---|---|
| Replies with someone else's details | R-201 Personal or sensitive data exposed | CTL-15 Data minimisation, CTL-19 Permissions in search | TST-10 Sensitive data leakage |
| A scam email gives it orders | R-203 Prompt injection | CTL-10 Outside content treated as data, CTL-12 Human approval, CTL-33 Red teaming | TST-08 Prompt injection tests |
| It sends emails on its own | R-704 Excessive agency | CTL-11 Least privilege, CTL-12 Human approval | TST-12 Agent boundary test |
| Staff stop reading its drafts | R-501 Overreliance | CTL-34 Meaningful human review | TST-21 Human oversight effectiveness |

The blind-spot check then adds R-702 (silent changes when the vendor updates its model), which nobody had mentioned.

## Where the taxonomy comes from

The risks are written in our own words and organized by the seven domains of the MIT AI Risk Repository's domain taxonomy, so they can be compared with the largest public collection of AI risk frameworks. Each risk is then mapped to the other main sources:

| Source | What it adds | Column |
|---|---|---|
| [MIT AI Risk Repository](https://airisk.mit.edu/) | 7 domains and 24 subdomains, built from a review of published AI risk frameworks | `mit_ai_risk_subdomain` |
| [OWASP Top 10 for LLM Applications 2025](https://genai.owasp.org/llm-top-10/) | Security risks of applications built on language models | `owasp_llm_2025` |
| [OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications/) | Security risks of AI agents that use tools and act | `owasp_agentic_2026` |
| [NIST AI 600-1, Generative AI Profile](https://doi.org/10.6028/NIST.AI.600-1) | 12 risks unique to or made worse by generative AI | `nist_ai_600_1` |
| EU AI Act | The articles most related to each risk | `eu_ai_act` |
| [Our investigations library](../commons/investigations.csv) | Real cases where the risk caused harm | `example_investigations` |

The controls follow the four categories of the [MIT AI Risk Mitigation Taxonomy](https://airisk.mit.edu/ai-risk-mitigations): governance and oversight, technical and security, operational process, and transparency and accountability. They are mapped to ISO/IEC 42001 Annex A and to the OWASP mitigations.

Other sources used while building it, and useful for going deeper:

- [MITRE ATLAS](https://atlas.mitre.org/matrices/ATLAS): attacker tactics and techniques against AI systems.
- [NIST AI 100-2: Adversarial machine learning taxonomy](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf).
- [Taxonomy of failure modes in agentic AI systems](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/final/en-us/microsoft-brand/documents/Taxonomy-of-Failure-Mode-in-Agentic-AI-Systems-Whitepaper.pdf) and its [2026 update](https://www.microsoft.com/en-us/security/blog/2026/06/04/updating-taxonomy-failure-modes-agentic-ai-systems-year-red-teaming-taught-us/) (Microsoft).
- [Sociotechnical harms of algorithmic systems](https://dl.acm.org/doi/10.1145/3600211.3604673) (Shelby et al.): a taxonomy of harms from the people's side.
- [A taxonomy of systemic risks from general-purpose AI](https://arxiv.org/abs/2412.07780).
- [The AI Model Risk Catalog](https://arxiv.org/pdf/2508.16672): what developers miss about real-world harms.
- Incident databases: the [AI Incident Database](https://incidentdatabase.ai/), the [AIAAIC Repository](https://www.aiaaic.org/) and the [OWASP agentic AI security incidents tracker](https://owasp-agentic-ai-security-incidents.lovable.app/).

## Risks beyond one system

Every one of the 24 MIT subdomains has at least one risk in the taxonomy. A few of them sit mostly outside what one organization controls when it checks one system: the race between AI developers to ship first (R-606), dangerous capabilities in the underlying model (R-708) and open questions about AI welfare and moral status (R-709).

They are included anyway, because an organization still has choices about them:

- **Race to deploy (R-606).** It can ask vendors how they test before release, refuse tools that change without notice, and ask itself whether it is adopting AI for its mission or because everyone else is.
- **Dangerous capabilities (R-708).** It can ask how the model was evaluated and choose providers that publish those evaluations.
- **AI welfare and moral status (R-709).** It can decide how it talks about AI tools, avoid presenting them as having feelings, and listen to what the people using them believe. The questions are open; being honest about that is part of the answer.

For these risks, the plan from `library_check.py` points mostly to governance controls and vendor questions rather than technical tests.

## Please read with care

- The mappings are our reading of each source, not an official crosswalk. Check the source before relying on a mapping, and tell us when we got one wrong.
- EU AI Act obligations depend on whether you build a system or use it, and on its risk level. The article references are a guide, not legal advice.
- The example thresholds in the testing table are examples. Every organization sets its own, with the people affected, **before** testing.
- The descriptions are our own. Names and IDs from OWASP, NIST and MIT are used only to point to their work; see each source for its licence.

## How it will grow

Version 0 is a starting point. Over the first year we will add risks and controls found in real audits and Destur Circles, link each risk to more incidents, and add worked examples for common systems: chatbots, email and document agents, scoring systems and hiring tools.
