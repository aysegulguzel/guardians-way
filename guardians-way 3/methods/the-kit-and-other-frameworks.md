# The kit and other frameworks

The kit is not tied to one framework. People arrive from different traditions: some know the NIST AI Risk Management Framework, some ISO/IEC 42001, some the EU AI Act, some human rights impact assessment. Each one sees part of the picture. This page shows where each step of the kit meets them, what each adds, and where each is thin.

The references are a guide to where to look, not an official crosswalk. Check the source texts before relying on them.

## The kit's own logic

```
stories and stakeholders → describe the system → risks as assumptions → controls → tests as hypotheses → evidence → decide, share and keep listening
```

Two ideas run through it. Stories come before registers: the people a system touches see risks that lists miss. And every risk score starts as an assumption, which testing confirms or not (see [`from-harm-to-metric.md`](from-harm-to-metric.md)).

## Where each step meets other frameworks

| Kit step | NIST AI RMF and TEVV-Athlon | ISO/IEC 42001 and 42005 | EU AI Act | Rights-based impact assessment (HUDERIA; Ada Lovelace Institute AIA) | CIDA (BABL AI) |
|---|---|---|---|---|---|
| **1. Stories and stakeholders** | GOVERN and MAP: context, stakeholders and impacts | 42001: context of the organization and interested parties; 42005: who is affected | Art. 27: fundamental rights impact assessment for some deployers | The heart of both: engaging the people affected, including through workshops | Context |
| **2. Describe the system** | MAP: purpose, setting and limits | 42001 Annex A: AI system life cycle and documentation | Art. 11 and 13: technical documentation and instructions for deployers | Description of the system and its setting | Context, Input, Decision, Action |
| **3. Risks as assumptions** | MAP and MEASURE; TEVV-Athlon stage 1, Articulate & Organize | 42001 clause 6.1: risk assessment and AI system impact assessment | Art. 9: risk management system | Identifying impacts on rights, democracy and the rule of law, and their severity | Risk identification in the audit |
| **4. Controls** | MANAGE | 42001 Annex A controls | Art. 9 to 15: data, logging, transparency, human oversight, accuracy, robustness, cybersecurity; Art. 26 for deployers | Mitigation plan | Controls tested in the audit |
| **5. Tests as hypotheses** | MEASURE; TEVV-Athlon stages 2 and 3: model tests, red teaming, user tests and field tests | 42001 clause 9.1: monitoring, measurement, analysis and evaluation | Art. 9: testing against defined metrics; Art. 15 | Less detailed on technical testing | Testing and evidence gathering |
| **6. Evidence and decision** | TEVV-Athlon stage 4, Synthesize & Interrogate, feeding MANAGE | 42001 clauses 9 and 10: review and improvement | Conformity assessment where required; Art. 26 for deployers | Decision and accountability for the mitigation plan | Audit opinion |
| **7. Share and keep listening** | MANAGE: monitoring and response | 42001 clause 9.1 and 10; Annex A on information for interested parties | Art. 72: post-market monitoring; Art. 73: serious incidents; Art. 49: registration for some systems | Ongoing engagement and review | Re-audit |

## What each adds, and where each is thin

**NIST AI RMF and the TEVV-Athlon draft (NIST AI 200-2).** The AI RMF gives a shared language that many organizations already use. The TEVV-Athlon draft adds the richest ideas for the MEASURE part, especially user tests and field tests, and asks for testable hypotheses and documented assumptions. It is voluntary and US-centred, and it says less about how to run participation in practice.

**ISO/IEC 42001 and 42005.** A certifiable management system and guidance for AI system impact assessment. Strong on structure, roles and continual improvement. It is written from the organization's point of view, and the standards are not free to read, which is itself a barrier for small organizations.

**EU AI Act.** The legal floor in Europe, with real obligations and enforcement. Its duties depend on the risk level and on whether you build or use a system, so many systems used by small organizations face few obligations. The fundamental rights impact assessment applies only to some deployers.

**HUDERIA (Council of Europe) and the Ada Lovelace Institute's algorithmic impact assessment.** Strongest on the people affected: rights, democracy, engagement and participation. They are lighter on technical testing and on how to turn concerns into evidence.

**CIDA (BABL AI).** A clear, plain way to describe any AI system and to structure an independent audit. It is designed for auditors, so it needs translation for community use.

**What the kit tries to add.** Stories first, the same discipline as an audit, the assumptions-to-evidence loop made explicit, and two things none of the frameworks provide: a community that learns together and a commons where results are shared.

## Sources

- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) and [NIST AI 200-2, the TEVV-Athlon Framework](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.200-2.ipd.pdf) (initial public draft)
- [ISO/IEC 42001](https://www.iso.org/standard/81230.html) and ISO/IEC 42005
- The EU AI Act, Regulation (EU) 2024/1689
- HUDERIA, the Council of Europe's methodology for the risk and impact assessment of AI systems from the point of view of human rights, democracy and the rule of law
- [Algorithmic impact assessment: user guide](https://www.adalovelaceinstitute.org/resource/aia-user-guide/) (Ada Lovelace Institute)
- [BABL AI impact assessments](https://journals.sagepub.com/doi/full/10.1177/2053951720983865)
