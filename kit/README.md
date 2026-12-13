# The kit

The kit is the centre of The Guardians' Way: a guided AI audit that a small organization or community group can run itself, with others, after a workshop.

## The audit cycle

1. **Stories.** The people the system touches say what could go wrong and what could go well. Nothing is scored before they have spoken.
2. **Describe the use case.** Context, inputs, decision and action (CIDA), in plain words.
3. **Identify and score risks.** By technology and by life cycle stage, with likelihood × magnitude and an owner for each risk. At this point every score is an assumption, and the risk card records why.
4. **Check the controls.** Entity-level AI governance controls, data controls, IT general controls, validation before go-live and monitoring after.
5. **Test.** Each important assumption becomes a hypothesis and a test, with a metric chosen from the harm and its cause. The risk is then scored again on the evidence.
6. **Decide and share.** A plain verdict, the residual risk someone agreed to live with, and, if the organization agrees, a risk card in the commons.

Every control is checked three ways, as auditors do:

- **Design:** does the control exist on paper, and would it work if followed?
- **Implementation:** is there evidence it is actually in place?
- **Effectiveness:** did it work when it mattered?

## Files

| File | What it is |
|---|---|
| [`risk-and-impact-assessment-toolkit.md`](risk-and-impact-assessment-toolkit.md) | The step-by-step risk and impact assessment, with two worked examples |
| [`ai-audit-controls-checklist.csv`](ai-audit-controls-checklist.csv) | Version 0 of the audit checklist: 35 controls, each with a plain-language question and what to look for in design, implementation and effectiveness |
| [`risk-card-template.yaml`](risk-card-template.yaml) | The format for recording and sharing a result |
| [`story-to-test.md`](story-to-test.md) | How to turn a risk story into a test for a chatbot or AI agent |
| [`risk-control-test-library.md`](risk-control-test-library.md) | How the three libraries below fit together, where they come from and how to use them |
| [`risk-taxonomy.csv`](risk-taxonomy.csv) | 42 AI risks from AI ethics, safety and security, covering all 24 subdomains of the MIT AI Risk Repository, mapped to the MIT AI Risk Repository, OWASP, NIST and the EU AI Act |
| [`controls-library.csv`](controls-library.csv) | 39 controls that reduce those risks, mapped to ISO/IEC 42001 Annex A and OWASP |
| [`testing-and-metrics.csv`](testing-and-metrics.csv) | 35 tests, from fairness metrics to prompt injection, retrieval quality, agent tool use, user tests, field tests and drift monitoring, with open tools and the evidence to keep |
| [`metrics-catalog.csv`](metrics-catalog.csv) | 40 ready-made metrics from DeepEval, RAGAS, Fairlearn and red teaming tools, with what each can and cannot show in an audit |

## About the checklist

The checklist is version 0, drafted from public frameworks. Each control points to the EU AI Act articles and ISO/IEC 42001 clauses it relates to, so that a self-run check also helps with compliance. These references are a guide, not legal advice: check them against the official texts before relying on them, and remember that many EU AI Act obligations depend on whether you build a system (provider) or use it (deployer), and on its risk level.

Open the CSV in any spreadsheet tool, filter by area and work through it together.

## The verdict

Each audit ends in one plain answer, with the evidence behind it:

- 🟢 **Ready to use**
- 🟡 **Use with safeguards** (listed)
- 🔴 **Not yet**
