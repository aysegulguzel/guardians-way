# A Practical AI Risk & Impact Assessment Toolkit

**Version:** 1.2 · **Last updated:** November 2026

- **Author:** [Ayşegül Güzel](https://www.linkedin.com/in/aysegulguzel/), an AI auditor, lecturer and community builder behind [AI of Your Choice](https://aysegulguzel.substack.com/), a community and lab for responsible AI.
- **Licence:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). You are free to share and adapt this material.
- **Framework inspiration:** this toolkit is guided by the CIDA (Context, Input, Decision, Action) narrative developed by [BABL AI](https://babl.ai). We thank them for their foundational work in making socio-technical assessments accessible.

## How to use this toolkit

1. **Why this matters:** the mission behind a risk assessment.
2. **The template (Parts A, B, C):** guiding questions to answer for your own AI system.
3. **Worked examples:** after each step, two illustrative cases, one from education and one from business.
4. **Appendix:** guides for identifying harms and their causes.

Follow the steps, answer the questions for your system, and use the examples as inspiration.

## Why this matters

This toolkit gives a simplified, step-by-step process for a socio-technical algorithmic risk and impact assessment. It is designed for any organization, whether a business, a nonprofit or a public institution, to identify, analyse and mitigate potential harms from AI systems.

AI is not just a technical issue; it is a socio-technical one. Its impact depends on the context in which it operates: the people, the existing inequalities and the decisions it influences. A risk assessment is the core of all responsible AI and governance work, because it is the act of pausing and reflecting on the potential impacts of our actions. It is not about finding a single right answer. It is an ongoing process of asking critical questions as a team. Start small, build understanding, and make it a continuous conversation.

## Part A: Context and scope

### Step 1: Assemble the team and review documentation

1. **Assessment date and lead:**
2. **Assessment team:** aim for diverse expertise: technical (data scientists, engineers), legal and compliance, ethics (AI ethicist, social scientist), product or business, domain experts (teachers, recruiters) and people with relevant lived experience.
3. **Documents reviewed:** system manuals, news articles, validation studies, privacy policies, model cards.

### Step 2: Describe the socio-technical context (CIDA)

**Context (the why and where)**
- Purpose: why is AI necessary for this use case? What are its intended benefits?
- Environment: what is the social and political environment? Which power imbalances or inequalities might the system interact with?
- Stakeholders: who are the direct and indirect stakeholders?
- Concerns: what are the known concerns or problems with the system?

**Inputs (the data)**
- Data sources: how was the training data collected? Externally or in-house? Do you have access to it?
- Data content: does the model use demographic information directly? What are the known limitations of the data?
- Documentation: what documentation exists for the dataset, for example a datasheet?

**Decision (how the algorithm works)**
- Algorithm type: supervised learning, deep learning, a large language model? Are third-party components used?
- Autonomy: is the system fully automated, or does it assist a human? Can a human easily override it?
- Interpretability: how hard is it to explain a decision? Is any explanation given to the people affected?
- Stakes: how high are the stakes of a wrong decision? How hard is it to reverse?

**Action (so what?)**
- User interaction: who uses the system directly? What training do they receive?
- Output: what do users see, and how do they use it?
- Consequences: what real-world actions follow from the output, and what are the downstream effects?

**Worked examples**

| CIDA | Education: Dropout Early Warning System (DEWS) | Business: AI hiring screener |
|---|---|---|
| **Context** | Purpose: identify students at risk of dropping out to give timely support. Environment: a school district with a known graduation gap between racial groups. | Purpose: screen high volumes of job applications efficiently. Environment: a tech industry with historical underrepresentation of women in technical roles. |
| **Inputs** | Test scores, attendance, disciplinary records (subjective) and demographic data (proxy). | Resumes (keywords, past employers) and education history. Keywords can be biased against non-traditional backgrounds. |
| **Decision** | A "high", "medium" or "low" risk score. Teachers may read "high risk" as "problem student". | A match score from 1 to 100. Recruiters may read low scores as "unqualified". |
| **Action** | Students labelled high risk are flagged for intervention. Impact: stigma and reinforced stereotypes. | Low-scoring candidates are rejected automatically. Impact: qualified, diverse candidates are screened out. |

### Step 3: Identify stakeholders

Brainstorm everyone affected. Consider those with the least power first, and think about intersectionality.

| Stakeholder category | Education (DEWS) | AI hiring screener |
|---|---|---|
| Direct users | Teachers, school administrators, counsellors | Recruiters, hiring managers |
| Directly affected | Students, parents | Job candidates |
| Indirectly affected | Local community, future employers | Candidates' families, competing companies |
| Institutional | School district, department of education, teachers' union | The company, HR, legal |

## Part B: Risk identification and analysis

### Step 4: Brainstorm potential harms and their causes

This step works best together. Diverse perspectives uncover harms one person would miss. Brainstorm openly, without judgement. For each stakeholder group, name the harm and connect it to its cause. Use the appendix for ideas.

| Harm ID | Harm (what negative impact could occur?) | Affected stakeholders | Cause (why would it happen?) |
|---|---|---|---|
| H-01 | | | |
| H-02 | | | |

### Step 5: Prioritize risks

Risk is a combination of a harm's **likelihood** and its **magnitude**.

- **Likelihood (how likely?), 1 to 3:** rare (1), occasional (2) or frequent (3). Consider historical data, system design and whether similar systems have caused this harm.
- **Magnitude (how bad?), 1 to 3:** minor (1), significant (2) or severe or irreversible (3). Consider the severity for one person, how many people are affected and whether the harm can be reversed.

| Harm ID | Likelihood (1–3) | Magnitude (1–3) | Risk score (L × M) | Justification and missing information |
|---|---|---|---|---|
| H-01 | | | | |
| H-02 | | | | |

**Risk score key:** 1–3 low · 4–6 medium · 7–9 high priority.

## Part C: Mitigation and monitoring

### Steps 6 and 7: Mitigation strategies and residual risk

For each harm, define a concrete action that reduces its likelihood or impact, an owner who is responsible for it and a deadline. Then name the residual risk: what may still remain after the mitigation.

| Harm ID | Mitigation (what concrete action will we take?) | Owner | Deadline | Residual risk |
|---|---|---|---|---|
| H-01 | | | | |
| H-02 | | | | |

**Worked example: from harm to mitigation (Steps 4 to 7)**

| | Education (DEWS) | AI hiring screener |
|---|---|---|
| **Affected stakeholder** | Students, especially from minority groups | Candidates, especially women in tech |
| **Harm** | Students are unfairly labelled high risk, causing stigma and lower self-esteem. | Qualified women are ranked lower, losing opportunities. |
| **Cause** | Bias: the model uses race and income as features. Transparency: no explanation. | Bias: trained on historical hiring data that penalizes resumes unlike past hires. |
| **Likelihood** | 3, confirmed by external analysis | 2, suspected from industry reports and internal hiring statistics |
| **Magnitude** | 3, severe impact on wellbeing and future prospects | 3, significant impact on careers and diversity goals |
| **Risk score** | 9, high priority | 6, medium priority |
| **Mitigation** | Remove demographic data from the model. Change the output from a risk label to a "needs support" suggestion with specific resources. | Recruiters manually review a random 20% of low-score applications to find and report bias. |
| **Owner and deadline** | Data science team, Q3 | Head of talent acquisition, Q4 |
| **Residual risk** | The model may still find proxies for demographics in other data. Needs ongoing monitoring for disparate impact. | Manual review catches only a sample of errors. The model bias remains and needs a full audit and retraining. |

## Appendix: harm and cause guides

### Guide 1: potential harms

*Adapted from [Microsoft's harms modelling](https://learn.microsoft.com/en-us/azure/architecture/guide/responsible-innovation/harms-modeling/type-of-harm) and the [Future of Privacy Forum](https://fpf.org/wp-content/uploads/2017/12/FPF-Automated-Decision-Making-Harms-and-Mitigation-Charts.pdf).*

| Harm category | Guiding question |
|---|---|
| **Emotional or psychological injury** | How could this system make someone feel stigmatized, anxious or misrepresented? |
| **Denial of consequential services** (opportunity and economic loss) | Could it deny someone a job, housing, education or another critical opportunity? |
| **Infringement on human rights** (dignity, privacy, liberty, environment) | How could it expose private information, control behaviour or reduce autonomy? |
| **Erosion of social and democratic structures** | Could it reinforce stereotypes, spread misinformation or weaken social cohesion? |

### Guide 2: potential causes

*Adapted from the [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) and BABL AI's research [The algorithm audit: scoring the algorithms that score us](https://www.researchgate.net/publication/348855548_The_algorithm_audit_Scoring_the_algorithms_that_score_us).*

| Cause | Guiding question |
|---|---|
| **Bias** | Does the training data reflect historical bias? Is the model more accurate for one group than another? |
| **Effectiveness** | How often does it make mistakes (false positives and negatives)? Is it easily fooled or broken? |
| **Transparency** | Is it a black box? Do people know AI is being used? Can an outcome be explained? |
| **Security and privacy** | Could it be hacked? Does it collect more data than it needs? |
| **Human–computer interaction** | Do users trust the AI blindly (automation bias)? Is the interface misleading? |

## Keep going together

This toolkit works best with other people in the room.

- **Join a Destur Circle:** a free, two-hour online gathering where we take one real public-sector algorithm, read the stories of the people it touched and practise this process together as its ethics committee.
- **Read the series:** the [AI of Your Choice newsletter](https://aysegulguzel.substack.com/) traces where these methods come from.
- **Share your story:** tell me how you used the toolkit and what was missing. The next version will grow from your answers.

*Let's bring the stories back.*
