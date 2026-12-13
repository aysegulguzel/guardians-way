# Testing that an audit can rely on

Model testing, red teaming and benchmarks are everywhere now. But a test only counts in an audit if someone else could check it, repeat it and reach the same conclusion. This page is about making tests audit-grade.

The tests themselves are listed in [`kit/testing-and-metrics.csv`](../kit/testing-and-metrics.csv), each with its metric, open tools and the evidence to keep.

## Three kinds of testing, and what each can prove

| Kind | What it is | What it can show | What it cannot show |
|---|---|---|---|
| **Benchmarks** | Standard public test sets, such as stereotype or safety benchmarks | How a model compares with others on a known task | How your system behaves with your users, data and context |
| **Red teaming** | People, tools or both actively trying to make the system fail | That a failure is possible, and how | That failures are rare. Finding nothing does not mean nothing is there |
| **Evaluation against criteria** | Your own test set, built from your risks and stories, with thresholds agreed in advance | Whether this system meets the bar you set, for this use | Anything outside the cases you tested |
| **User tests** | Real or representative users do realistic tasks with the system while you observe and measure | How people actually understand, use and rely on the system | How it behaves at scale or over time |
| **Field tests** | A small, supervised pilot in the real setting, with stop rules agreed in advance | Whether the assumptions hold with real people, data and pressures | Rare harms the pilot is too small or short to show |

An audit usually needs several of these: benchmarks when choosing a model, red teaming to find what could go wrong, evaluation against criteria to decide whether the system is ready, and user and field tests to see what happens when people meet it. The last two are where much of the field still needs to grow.

## Eight rules for audit-grade tests

**Rule zero: a test checks an assumption.** By the time you test, the risk assessment has produced assumptions: which harms could happen, to whom, why, how likely and how bad. A test exists to confirm or reject one of them. Picking a metric and running a script without that link is evaluation theatre. Write the assumption and the hypothesis in the risk card first, and choose the metric from the harm and its cause (see [`from-harm-to-metric.md`](from-harm-to-metric.md)). After testing, score the risk again on the evidence.

1. **Start from the risk.** Every test traces to a risk in the [taxonomy](../kit/risk-taxonomy.csv) and, where possible, to a story. A metric that measures nothing anyone cares about is noise. ([Measuring what matters](https://oxrml.com/measuring-what-matters/) shows how often benchmarks miss what they claim to measure.)
2. **Set the threshold before you test.** Agree what counts as a pass with the system owner and the people affected, and write it down. Moving the bar after seeing the results is the most common way tests stop meaning anything.
3. **Write a test plan.** What is tested, with which data, how many cases, by whom, and what each result means for the verdict.
4. **Make it repeatable.** Record the model and version, the date, the settings (such as temperature), the prompts and the test set. AI systems change without notice, so a result without a version and a date cannot be checked later.
5. **Use enough cases, and show the uncertainty.** A pass rate from 20 examples is a guess. Report confidence intervals, and say how many cases were run. ([A statistical approach to model evaluations](https://www.anthropic.com/research/statistical-approach-to-model-evals); [Adding error bars to evals](https://arxiv.org/abs/2411.00640); [Hypothesis testing for AI audits](https://cdt.org/insights/hypothesis-testing-for-ai-audits/).)
6. **Check the grader.** When another AI model grades the outputs, check a sample by hand and report how often people and the model agree. ([Who validates the validators?](https://arxiv.org/abs/2404.12272))
7. **Keep the evidence.** Inputs, outputs, logs, grading notes and the decision. The `evidence_to_keep` column says what each test needs. For agents, keep the full logs of what the agent did, not only its final answer. ([Log analysis is necessary for credible evaluation of AI agents](https://arxiv.org/pdf/2605.08545).)
8. **Save a baseline and test again.** The first passing run becomes the baseline. Re-run the same tests after every change and on a schedule, and compare. This is how silent changes are found.

## How a test becomes evidence for a control

Controls are checked three ways (see the [kit](../kit/README.md)). Tests answer the third question, effectiveness:

| Check | Question | Example for "human approval before high-impact actions" (CTL-12) |
|---|---|---|
| Design | Would the control work if followed? | The agent's settings require approval for payments and outside emails |
| Implementation | Is it in place? | A screenshot of the setting and a sample of approval records |
| Effectiveness | Did it work? | TST-12: in 50 attempts to make the agent send emails on its own, none were sent without approval |

## Ready-made metrics: useful, with care

Libraries such as DeepEval and RAGAS offer dozens of ready-made metrics: faithfulness, answer relevancy, context recall, task completion, tool correctness, toxicity, PII leakage and more. [`kit/metrics-catalog.csv`](../kit/metrics-catalog.csv) lists 40 of them, links each to a test in the kit and adds a note for auditors. Four things to keep in mind:

- **Most of them use an AI model as the judge.** The score is only as good as the judge. Check a sample by hand, report how often people and the judge agree, and record the judge model and its version (rule 6).
- **Names can promise more than they measure.** Faithfulness checks that an answer sticks to the retrieved documents, not that it is true. If the documents are wrong, a faithful answer is still wrong. Relevancy checks that the answer is on topic, not that it is correct.
- **Single-output bias and toxicity scores are not fairness tests.** They judge one answer at a time. Whether a system treats groups differently needs group comparison and paired testing (TST-01, TST-02, TST-04).
- **Custom criteria are where stories come in.** G-Eval in DeepEval and Aspect Critic or rubrics in RAGAS score outputs against criteria you write. Writing a storyteller's concern as the criterion is a direct way to turn a risk story into a repeatable test.

## Open tools

All of these are free and open source, or free to use. Pick the simplest one that does the job.

| Tool | Good for | Link |
|---|---|---|
| promptfoo | Building your own test sets and re-running them; red teaming chatbots | [github.com/promptfoo/promptfoo](https://github.com/promptfoo/promptfoo) |
| garak | Automated scanning of language models for known weaknesses | [github.com/NVIDIA/garak](https://github.com/NVIDIA/garak) |
| PyRIT | Automated red teaming, including multi-turn attacks | [microsoft.github.io/PyRIT](https://microsoft.github.io/PyRIT/latest/) |
| Inspect | Writing and running evaluations, including agent tasks | [github.com/UKGovernmentBEIS/inspect_ai](https://github.com/UKGovernmentBEIS/inspect_ai) |
| Project Moonshot | Benchmarks and red teaming in one place | [github.com/aiverify-foundation/moonshot-cicd](https://github.com/aiverify-foundation/moonshot-cicd) |
| Petri and Bloom | Automated behaviour audits of models in multi-turn scenarios | [Petri](https://www.anthropic.com/research/petri-open-source-auditing); [Bloom](https://www.anthropic.com/research/bloom) |
| DeepEval | Ready-made metrics for chatbots, document search, agents and conversations, plus custom criteria (G-Eval) | [github.com/confident-ai/deepeval](https://github.com/confident-ai/deepeval) |
| RAGAS | Metrics for document search (retrieval) systems and agents, including comparison with reference answers | [github.com/explodinggradients/ragas](https://github.com/explodinggradients/ragas) |
| Fairlearn | Comparing outcomes and errors across groups | [fairlearn.org](https://fairlearn.org/) |
| AIF360 | Fairness metrics and bias mitigation | [github.com/Trusted-AI/AIF360](https://github.com/Trusted-AI/AIF360) |
| Aequitas | Bias audit reports for scoring systems | [github.com/dssg/aequitas](https://github.com/dssg/aequitas) |
| audit-AI | Statistical tests for differences in outcomes | [github.com/pymetrics/audit-ai](https://github.com/pymetrics/audit-ai) |
| Evidently | Monitoring data and model drift | [github.com/evidentlyai/evidently](https://github.com/evidentlyai/evidently) |

Public benchmarks mentioned in the testing table: [AILuminate](https://arxiv.org/abs/2503.05731), [HarmBench](https://arxiv.org/abs/2402.04249), [Phare](https://phare.giskard.ai/) (multilingual), [OS-Harm](https://arxiv.org/abs/2506.14866) (computer-use agents), BBQ and its multilingual version [MBBQ](https://www.semanticscholar.org/paper/MBBQ%3A-A-Dataset-for-Cross-Lingual-Comparison-of-in-Neplenbroek-Bisazza/0edc2883c836aad28e559d4a4ceff805dbe808bb), and [SESGO](https://www.semanticscholar.org/paper/SESGO%3A-Spanish-Evaluation-of-Stereotypical-Outputs-Robles-Bernal/4043fdad861e78a06daa5b28ce778d679f11260f) (Spanish). Benchmarks have known limits; read [Can we trust AI benchmarks?](https://arxiv.org/abs/2502.06559) before relying on one.

## Further reading

- [OWASP GenAI Red Teaming Guide](https://genai.owasp.org/resource/genai-red-teaming-guide/)
- [NIST AI 800-2: Practices for automated benchmark evaluations](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.800-2.ipd.pdf) (draft)
- [CDEI techniques for assuring AI systems](https://cdeiuk.github.io/ai-assurance-guide/techniques)
- [Testing AI agents for data leakage risks in realistic tasks](https://sgaisi.sg/resources/testing-ai-agents-for-data-leakage-risks-in-realistic-tasks/) (Singapore AI Safety Institute)
- [Evaluating and mitigating discrimination in language model decisions](https://arxiv.org/abs/2312.03689): a worked method for paired testing
- [Who evaluates AI's social impacts?](https://arxiv.org/abs/2511.05613): what first- and third-party evaluations cover, and what they miss
