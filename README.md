# The Guardians' Way

**An open AI audit kit, community and commons for those who are the guardians of their principles.**

A six-person nonprofit connects an AI agent to its inbox. A parents' association learns that the school now uses an algorithm to flag students at risk of dropping out. A teachers' union is told the new scheduling tool is "fair by design". They all ask the same question: can we trust this system?

Today, only large organizations can pay auditors to find out. Everyone else gets a vendor's PDF.

I have spent years as a certified AI auditor, and I believe this should change. Auditing should not belong only to a small group of certified specialists. It can be done by the people who care most about what a system does to others: a journalist, a union, a parents' association, a small team that wants to stay true to its values. Anyone who can read a dashboard can ask whether a system is doing what its makers claim.

This repository is the seed of that idea. It is early, honest work in progress.

## Three pillars

| | What it is | Where it lives |
|---|---|---|
| **Community** | Workshops where people learn the foundations (risks, controls, technology, audit standards) and use the kit on a real case. Recorded and open, so anyone can learn at their own pace. | [`community/`](community/) |
| **Kit** (the centre) | A guided, open AI audit: entity-level AI governance controls, the risks of each AI use case, and the controls that reduce them, checked for design, implementation and effectiveness. Every check starts from the stories of the people the system touches. | [`kit/`](kit/) |
| **Commons** | A shared library. Organizations that choose to can publish their audits, and we collect public investigations that show how harms were found, so nobody starts from zero. | [`commons/`](commons/) |

## What is here today

- [`kit/risk-and-impact-assessment-toolkit.md`](kit/risk-and-impact-assessment-toolkit.md): the practical toolkit I use in workshops, with two worked examples.
- [`kit/ai-audit-controls-checklist.csv`](kit/ai-audit-controls-checklist.csv): version 0 of the audit checklist, with plain-language questions and the evidence to ask for, mapped to the EU AI Act and ISO/IEC 42001.
- [`kit/risk-card-template.yaml`](kit/risk-card-template.yaml): the open format for sharing a result in the commons.
- [`kit/story-to-test.md`](kit/story-to-test.md): how a risk story becomes a test you can run on a chatbot or AI agent.
- [`kit/risk-control-test-library.md`](kit/risk-control-test-library.md): a linked library of 42 AI risks, 39 controls, 35 tests and a catalogue of 40 ready-made metrics, covering AI ethics, safety and security, so that stories are checked against the whole map of known risks.
- [`commons/investigations.csv`](commons/investigations.csv): 39 public investigations of real systems, and the methods that uncovered each harm.
- [`commons/cases/`](commons/cases/): the first full entries, starting with Sweden's welfare fraud algorithm.
- [`community/`](community/): the formats for the workshops and the Destur Circles.
- [`methods/`](methods/): where these methods come from, how a metric follows from the harm, how the kit meets other frameworks, how to make tests an audit can rely on, and a glossary.
- [`tools/`](tools/): small scripts that turn a risk card into a readable report and turn chosen risks into an audit plan.

## Where this is going

The first year focuses on the AI audit itself. Data, model testing, vendor and cyber security modules follow. See [`ROADMAP.md`](ROADMAP.md), which also lists ideas we are exploring: a story wall for potential risks, and pairing organizations with the people their algorithms touch.

The long-term hope is a shift from risk assessment to impact assessment, from protecting ourselves to imagining what could go well. See [`VISION.md`](VISION.md).

## How to take part

- Use the kit and tell me what was missing.
- Join a free Destur Circle, an online gathering where we assess one real public algorithm together.
- Add an investigation or a correction to the commons. See [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Who is behind this

I am Ayşegül Güzel, an AI auditor, lecturer in responsible AI and community builder, and the person behind [AI of Your Choice](https://aysegulguzel.substack.com/), a community and lab for responsible AI. Some of the work this builds on is listed in [`BACKGROUND.md`](BACKGROUND.md).

## Licence

Written material is shared under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Code is shared under the MIT licence. See [`LICENSE-NOTES.md`](LICENSE-NOTES.md).

*Audit-grade rigour, community-grade listening.*
