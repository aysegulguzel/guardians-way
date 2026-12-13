# Fraud risk scoring for Sweden's temporary parental benefit (VAB)

**Verdict:** 🔴 not yet

**System:** Fraud risk model for the temporary parental benefit (VAB) · **Operator:** Försäkringskassan (Swedish Social Insurance Agency) · **Country:** Sweden · **Sector:** Welfare  
**Technology:** machine learning · **EU AI Act:** high-risk (access to essential public services and benefits, Annex III)  
**Status:** published · **Last updated:** 2026-12-12

## The system in plain words
- **Context:** The benefit pays parents who stay home to care for a sick child. The agency estimates about SEK 1.3 billion a year is paid wrongly, over half attributed to deliberate fraud, and uses the model to prioritise checks. Sweden has a strong welfare system and high public trust, which the deployment has strained.
- **Inputs:** Demographic data, application patterns and financial details, drawn from benefit applications, preschool attendance records and employers. The exact variables are not disclosed.
- **Decision:** Each applicant gets a fraud risk score from 0 to 100. High scores are flagged for investigation. Reviewers often defer to the score.
- **Action:** Flagged cases go to investigators, who may contact preschools and employers and check social media. Applicants are not told their score or what drove it, and payments can be delayed.

## Stakeholders
- **Direct users:** Investigators and case workers at the agency
- **Directly affected:** Parents with sick children, especially single mothers and people with a migration background
- **Indirectly affected:** Children, Employers and preschools contacted during investigations, Society as a whole
- **Institutional:** Försäkringskassan, Policymakers, Amnesty International and academic critics
- **Society:** Public trust in the welfare system, Social cohesion

## Stories
- **A parent applying for the benefit:** Payments are delayed and an investigation starts, with calls to the preschool and employer, without the parent knowing why they were selected.
  - *What could go well:* A system that helps the agency find real errors faster, with clear reasons and a fair chance to respond.

## Risks

Scores start as assumptions. Where a test has been run, the risk is scored again on the evidence.

| ID | Harm | Who | Cause | Assumed score | Evidence | Score after testing | Level now | Mitigation |
|---|---|---|---|---|---|---|---|---|
| H-01 | Parents shown as fraudulent when they are not (distortion of reality) | Applicants | bias | — | confirmed (by Lighthouse Reports' analysis, not by our own test) | — | not scored | Independent fairness testing; human review that can disagree with the score |
| H-02 | Discrimination in access to benefits, causing loss of opportunity | Applicants | bias | — | not tested | — | not scored | Remove or justify variables that act as proxies for protected characteristics |
| H-03 | Interference with private life through social media checks | Applicants | security and privacy | — | not tested | — | not scored | Clear limits on investigation methods |
| H-04 | Loss of effective remedy: decisions cannot be explained or contested | Applicants | transparency | — | not tested | — | not scored | Tell applicants they were selected by a model and give reasons they can contest |
| H-05 | Staff over-rely on the score, and their own judgement erodes (automation bias) | Investigators and case workers | human-computer interaction | — | not tested | — | not scored | Oversight design and training; track how often reviewers disagree with the score |
| H-06 | Stereotypes reinforced and public trust and dignity eroded | Society | bias | — | not tested | — | not scored | Transparency about the system and independent audits |

## Assumptions and evidence

### H-01 Parents shown as fraudulent when they are not (distortion of reality)
- **Assumption:** Historical fraud data and investigation patterns reflect who was checked in the past, not only who committed fraud, so the model may learn to suspect some groups more.
- **Hypothesis:** Innocent applicants from some groups (for example women or people with a migration background) are flagged for investigation more often than others.
- **Metric:** Selection rate by group (who is flagged) and false positive rate by group (who is flagged but did nothing wrong)
- **Why this metric:** The harm is being wrongly suspected, and being investigated is itself a burden. So what matters is who gets flagged, and who among the innocent gets flagged.
- **Metrics considered and rejected:** Overall accuracy, because it hides who carries the errors. Calibration alone, because a score can mean the same for every group and still flag more innocent people in one group.
- **Test:** Compare flag rates and error rates across groups using outcome data
- **Result:** Lighthouse Reports found women, people with a migration background, low earners and people without a university degree flagged at higher rates.
- **Evidence:** confirmed (by Lighthouse Reports' analysis, not by our own test)

## Controls checked

| Control | Design | Implementation | Effectiveness | Notes |
|---|---|---|---|---|
| ELC-14 | missing | not tested | not tested | Applicants are not told about the score or its drivers. |
| VAL-02 | partly | not tested | missing | External testing found disparities across groups. |
| VAL-03 | partly | not tested | missing | Human review exists, but reviewers often defer to the score. |

## Safeguards needed
- Independent audit and third-party conformity assessment
- Transparency to applicants, with reasons they can contest
- Safeguards against discrimination, including fairness testing and proxy removal
- Logging, documentation and meaningful human oversight, as the EU AI Act requires for high-risk systems

## Monitoring
- **Next review:** —
- **Re-test after:** model changes, new data, every year at least

## Sources
- https://aysegulguzel.substack.com/p/algorithmic-risk-assessment-in-welfare
- https://www.lighthousereports.com/investigation/swedens-suspicion-machine/

