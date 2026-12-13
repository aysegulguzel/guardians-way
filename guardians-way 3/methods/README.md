# Methods

Where the kit's methods come from, and how to choose between them.

- [`audit-vs-assurance.md`](audit-vs-assurance.md): assessment, audit and assurance in plain words.
- [`from-harm-to-metric.md`](from-harm-to-metric.md): why a metric must follow from the harm and its cause, with COMPAS as a worked example and a guide to fairness metrics.
- [`the-kit-and-other-frameworks.md`](the-kit-and-other-frameworks.md): where each step of the kit meets the NIST AI RMF and TEVV-Athlon, ISO/IEC 42001 and 42005, the EU AI Act, HUDERIA, the Ada Lovelace Institute's impact assessment and CIDA.
- [`testing-for-audit.md`](testing-for-audit.md): how to make model testing, red teaming and benchmarks count as audit evidence, with open tools.
- [`glossary.md`](glossary.md): the words auditors use, explained for everyone else.

## A short history

The longer story is in my essay [A practical map of AI risk and impact assessment](https://aysegulguzel.substack.com/p/a-practical-map-of-ai-risk-and-impact). In brief, today's AI risk methods come from two families:

- **Methods that protect the organization:** risk registers, likelihood × magnitude scoring, the ISO 31000 loop and the banks' three lines model. Most AI governance leans on this family.
- **Methods that listen to people outside it:** impact assessment, which began with environmental law in 1969 and was, from the start, the method with a seat for the public. It later spread to privacy, to Canada's algorithmic impact assessment and to the EU AI Act's fundamental rights impact assessment.

The kit brings the two together. It keeps the rigour of the first family and puts the listening of the second at the start: risk stories before risk registers.

## Choosing a framework

| If you are… | Start with |
|---|---|
| A small nonprofit using a few AI tools | The NIST AI Risk Management Framework as a shared language, and a light impact assessment of one tool with two or three people it affects |
| A public body deploying a high-risk system under the EU AI Act | The fundamental rights impact assessment, with an engagement step borrowed from HUDERIA or the Ada Lovelace Institute's approach |
| A team assessing one high-stakes system | ISO/IEC 42005 with likelihood × magnitude, the affected people involved before scoring, then red teaming of their concerns |
| An organization governing many AI systems | ISO/IEC 42001, the AI management system standard |

Each framework does its job. None of them does the listening for you.

## What keeps an assessment alive

1. People who do not own the system, including the people affected, are in the room, and someone has a duty to respond to them.
2. Stories make the risks felt, not only recorded.
3. The assessment is revisited when the system or its context changes, not filed once a year.
