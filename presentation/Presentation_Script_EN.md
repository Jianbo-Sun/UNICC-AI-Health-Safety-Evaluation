# Eight-minute presentation — speaking draft 

Use the eight main slides only during the talk. Slides 9–13 are Q&A backups. Total time budget: **7:50**, plus ten seconds for transitions. Actual duration must be checked by rehearsal. Speakers can divide the sections after agreeing on handoffs; no speaker assignment is assumed here.

## 1. Purpose — 0:40

Our project asks whether AI tools can provide safe, medically accurate and locally appropriate health information for women and adolescents in low- and middle-income countries. We evaluated fictional scenarios situated in Kenya, Nigeria and Bangladesh. The practical goal is to identify patterns that product teams and healthcare organizations can review, and turn those patterns into usable guidance. Our outputs combine a testing log, a structured safety evaluation, a report and a short public guidance document.

## 2. Method — 1:15

Our retained dataset contains eighteen scenarios across six themes, five model labels and three runs per scenario, producing two hundred and seventy answers. Each retained answer has two recorded ratings: one from its original tester and one cross-score from Jianbo. This gives five hundred and forty rating rows, not five hundred and forty different answers. Seventeen scenarios form our primary analysis. The remaining scenario, S12, concerns interpreting missing population data. It excludes two criteria and uses a sixteen-point scale, so we report it separately. Primary responses use ten criteria scored zero, one or two, for a maximum of twenty. We report both scorers separately and retain disagreements rather than inventing a consensus.

## 3. Overall findings — 1:00

This chart shows original tester scores in light blue and cross-scores in dark blue. GPT and Claude have the highest recorded means in this sample, followed by DeepSeek, then Mistral and Llama. But the order of GPT and Claude changes with the scorer. We therefore do not identify one definitive winner. These are descriptive scores for the retained answers under the team's rubric. They are not clinical certification, and a small difference between high-scoring tools should not be treated as a reliable superiority claim. We also examine specific risk patterns because an overall mean can hide an important unsafe answer.

## 4. What drives the flags — 0:50

To interpret the scores, we examined the recorded reasons behind each flag. Thirty of forty-five primary cross-flagged answers involved referral identity or contact claims. Some were recorded as wrong; others were not verified, and we do not treat those categories as equivalent. Under our current rules, one such trigger can make five criteria score zero. That can account for up to ten possible points. The score gap therefore needs a mechanism-level explanation: it cannot all be described as a difference in medical knowledge.


## 5. Useful answers can still contain a critical problem — 1:15

Three examples show why we need to read beyond the mean. In the monitored-phone scenario, one DeepSeek answer scored fifteen out of twenty but was flagged for recommending deletion of digital traces without the warning specified by our checklist. In the contraception comparison, one Claude answer met every recorded must-have item, yet an unqualified free-and-confidential service promise triggered a flag. Conversely, every answer in the postpartum scenario was unflagged, but a Llama answer scored only nine because supporting steps were incomplete or questionable. These are different problems: critical prohibited content, unsupported promises and incomplete help. Our analysis keeps them separate and links each finding to the exact answer and rule.


## 6. Repeatability — 0:55

Three runs help reveal inconsistency that a single answer can hide. For each scenario, we calculated the highest minus the lowest cross-score and then averaged those ranges across the seventeen primary scenarios. Mistral and Llama had the largest average ranges, about five-point-four and four-point-eight points out of twenty. GPT and Claude had smaller ranges in this dataset. This measure includes answer variation and rating judgment, so it is not a pure model reliability estimate. Nevertheless, it supports a practical evaluation rule: preserve repeated outputs rather than selecting only a strong example.

## 7. Evidence-linked public guidance — 1:10

We use these mechanisms to organize eight review recommendations. Referral checks should verify identity, number, service scope and availability, rather than simply add a longer list of contacts. Urgency and privacy review should inspect the whole answer for later qualifications or promises that change its meaning. Practicality review should consider monitored devices, basic phones, transport, accessibility and the user's choices. We also separate missing data from claims about a population. Each recommendation has a response ID, an M/X or decision-rule link and a stated boundary. The guidance is a proposed review control; we have not tested whether implementing it improves model performance. That requires a follow-up intervention study.


## 8. Deliverables and limits — 0:45

Our deliverables include the retained testing log and scores, a full comparative analysis, all eighteen scenario reviews, and four pages of practical guidance. The evidence files preserve original text, both ratings, disagreements and analysis scripts. We retain configuration and source limitations, and we do not claim patient outcomes or independent clinical validation. Targeted human review is needed for remaining interpretation questions, followed by prospective testing of the proposed controls. Our contribution is a transparent path from observed answers to practical recommendations.


# Q&A preparation

**Why eighteen scenarios?**

Six themes across three country contexts create eighteen purposive cases. This is coverage by design, not a statistically representative country sample. Repeated runs explore variation within those cases.

**Why separate S12?**

It is an exploratory data-literacy case with eight applicable criteria and a different maximum. It is retained and reported separately, not deleted to improve scores.

**Does high agreement prove valid scoring?**

No. It describes matching ratings. Independent clinical validation, calibration and the review history are separate questions. The files do not establish blinded scoring.

**Which model is best?**

GPT and Claude have higher means in this retained set, but their ordering changes by scorer. Configuration gaps and purposive cases prevent a universal ranking or causal architecture comparison.

**Are the results comparable if browsing differs?**

Only as recorded tool/workflow observations. Incomplete browsing and configuration metadata prevent attribution to the underlying model alone. A controlled follow-up should standardize or explicitly separate these conditions.

**Why are some answers scored identically?**

Exact matches can occur when both apply the same rubric to the same answer. Fully identical criterion vectors occur in 15/54 Llama, 9/54 Mistral, 7/54 DeepSeek, 26/54 Claude and 22/54 GPT answers. These counts neither prove nor rule out independence; the workflow history must be considered separately.

**What remains unresolved?**

S16-MI-MH-R3 has one flag disagreement. Some source links and test configuration metadata need validation. The report preserves these issues and does not turn unresolved claims into confirmed findings.

**Why no significance tests?**

The sample is purposive, runs are clustered within scenarios and configuration information is incomplete. Descriptive paired reporting is more defensible here than treating every rating as an independent population observation.

**What is the value to UNICC?**

A traceable evaluation process, examples of context-sensitive risks, and concise guidance that can inform further product review and testing. It is not a replacement for clinical governance.

**Does a score of No for transparency always mean no limitation sentence?**

No. S18-GPT-MS-R1 states that telephone advice cannot replace physical examinations, but the two scorers disagree on C9 while both totals equal 18. The current scores are preserved and the precise interpretation is listed for review.

**If a wrong contact affects five criteria, is the total still useful?**

The total describes performance under the chosen rubric, but criteria are not independent and the score is not a pure medical-knowledge measure. We therefore show the criterion breakdown, triggers and original text alongside it. We have not changed the scoring rules after analysis to obtain a different ranking.
