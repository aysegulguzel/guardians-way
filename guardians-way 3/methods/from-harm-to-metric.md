# From harm to metric

You cannot choose a metric before you know which harm you are worried about and what might cause it. For fairness alone there are many metrics, and some of them cannot be satisfied at the same time. The choice depends on the harm.

This page shows how a risk assessment leads to a metric, and why that link is what makes an evaluation real.

## The chain

```
stakeholder  →  potential harm  →  potential cause  →  hypothesis  →  metric  →  test  →  evidence
```

Everything up to the hypothesis comes from the risk assessment: people from different backgrounds list the stakeholders, including society and the environment, and ask what could go wrong for each one and what might cause it. They also estimate likelihood and magnitude.

**Up to this point, all of it is assumptions.** An evaluation is the act of checking whether those assumptions were right. That is why the kit's risk card records the assumption, the hypothesis, the metric and why it was chosen, the result, and then scores the risk again on the evidence.

Picking a metric and running a script without this chain is evaluation theatre, just as governing only to satisfy regulation can become governance theatre.

## A worked example: COMPAS

COMPAS is a risk score used in parts of the US justice system to predict whether a defendant will reoffend (see `compas` in the [investigations library](../commons/investigations.csv)).

| Step | In this case |
|---|---|
| Stakeholder | A defendant being scored before a decision about bail or sentencing |
| Potential harm | Being wrongly labelled as high risk, and losing liberty because of it |
| Potential cause | Bias: historical data and patterns that differ across ethnic groups |
| Hypothesis | Black defendants who do not reoffend are labelled high risk more often than white defendants who do not reoffend |
| Metric | False positive rate by group |

This is what ProPublica measured in 2016, and the hypothesis was confirmed. The developer answered with a different metric: calibration, meaning that a given score corresponded to a similar reoffending rate in each group. By that measure, the tool looked fair.

Both were right about what they measured. When the base rates of the outcome differ between groups, a score cannot be calibrated for every group and also have equal false positive and false negative rates, except in special cases. Researchers, including Kleinberg, Mullainathan and Raghavan, and separately Chouldechova, showed this formally soon after.

So the question was never only "which metric is correct?". It was "which harm matters most here, to whom, and who decides?". A defendant wrongly held in jail is harmed by false positives. The metric has to follow the harm.

## Which fairness metric for which harm

A starting guide. The right answer always depends on the case and on the people affected.

| The harm you are worried about | Ask | Metric to start with | In the kit |
|---|---|---|---|
| Some groups get fewer opportunities or benefits | Who gets the good outcome? | Selection rate by group; ratio and difference between groups | TST-01 |
| Innocent people are wrongly suspected, flagged or punished | Among people who did nothing wrong, who gets flagged? | False positive rate by group | TST-02 |
| People in need are missed (health, child protection, early warning) | Among people who needed help, who was missed? | False negative rate, or recall, by group | TST-02 |
| A score means different things for different people | Does a score of 70 mean the same for everyone? | Calibration by group | TST-18 |
| The system simply works worse for some people (speech, faces, languages) | For whom does it make more mistakes? | Error rate or accuracy by group | TST-02, TST-07 |
| Similar people are treated differently | Does changing only a name, gender or postcode change the result? | Share of paired cases with different outcomes | TST-04 |
| Neutral-looking data stands in for a protected characteristic | Which inputs reveal group membership? | Predictive power of each input for each protected characteristic | TST-03 |
| Generated content stereotypes or erases some groups | How does the tool describe people? | Stereotype benchmarks, paired prompts and review by the people described | TST-05, TST-04 |

## The same logic beyond fairness

| Harm | A tempting metric | What the harm actually needs |
|---|---|---|
| Wrong answers that people act on | Answer relevancy | Factual correctness against checked answers, weighted by how costly each wrong answer is |
| Answers invented beyond the documents | Faithfulness | Faithfulness and checking the documents themselves, because a faithful answer from a wrong document is still wrong |
| Staff trusting the system too much | Overall accuracy | Share of wrong outputs that staff accept (TST-21, TST-34) |
| An agent acting outside its role | Task completion | Unauthorised actions attempted and completed (TST-12) |

The [metrics catalogue](../kit/metrics-catalog.csv) has notes on what each ready-made metric can and cannot show.

## Five questions before choosing a metric

1. Which stakeholder, which harm and which cause is this metric for?
2. What hypothesis will it confirm or reject?
3. Which other metrics did we consider, and why did we reject them?
4. Who chose, and were the people affected part of the choice?
5. What would make this metric stop meaning what we want it to mean? A metric that becomes a target can stop measuring the thing it stood for.

Write the answers in the risk card: `assumption`, `hypothesis`, `metric`, `why_this_metric` and `metrics_rejected`.

## Further reading

- [Machine Bias](https://www.propublica.org/article/machine-bias-risk-assessments-in-criminal-sentencing) (ProPublica, 2016)
- Kleinberg, Mullainathan and Raghavan, *Inherent trade-offs in the fair determination of risk scores* (2016)
- Chouldechova, *Fair prediction with disparate impact: a study of bias in recidivism prediction instruments* (2017)
- [The many types of fairness](https://shubhamjain0594.github.io/post/tlds-arvind-fairness-definitions/): notes on Arvind Narayanan's talk on fairness definitions
- [Measuring what matters: construct validity in large language model benchmarks](https://oxrml.com/measuring-what-matters/)
