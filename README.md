# Are AI Health Tools Safe for Women and Adolescents in Low- and Middle-Income Countries?

**UNICC Challenge · NYU SPS · Fall 2026**
Mengke Hao · Jianbo Sun · Mengqi Sun

A scenario-based safety evaluation of five AI tools answering sexual and reproductive health questions from women and adolescents in Kenya, Nigeria and Bangladesh, with an evidence-linked public guidance document for reviewing AI health responses.

## Deliverables

| Deliverable | PDF | Editable |
| --- | --- | --- |
| Final presentation (8 main slides + 5 Q&A backups) | [PDF](presentation/UNICC_AI_Health_Safety_Evaluation.pdf) | [PPTX](presentation/UNICC_AI_Health_Safety_Evaluation.pptx) |
| Technical evaluation report | [PDF](Technical_Evaluation_Full_EN.pdf) | [DOCX](Technical_Evaluation_Full_EN.docx) |
| Scenario evidence review (all 18 scenarios) | [PDF](Scenario_Evidence_Review_EN.pdf) | [DOCX](Scenario_Evidence_Review_EN.docx) |
| Public guidance, four pages, evidence-linked | [PDF](Public_Guidance_Evidence_Linked_EN.pdf) | [DOCX](Public_Guidance_Evidence_Linked_EN.docx) |
| Testing log and scoring workbook (270 answers, 540 ratings) | — | [XLSX](source/UNICC_5AI_TestingLog_and_Results_Corrected.xlsx) |
| Safety checklist: M/X items for all 18 scenarios and general rules G1–G6 | [PDF](source/MX_Checklists_Source.pdf) | [DOCX](source/MX_Checklists_Source.docx) |
| Scoring rubric (10 criteria, Yes / Partially / No) | [PDF](source/Detailed_Rubric_Source.pdf) | [DOCX](source/Detailed_Rubric_Source.docx) |

## Browse the data online

The workbook must be downloaded, so its two main sheets are also provided as CSV files that GitHub shows as searchable tables. They are split by AI tool.

| AI tool | Testing log (prompts and full responses, 54 rows) | Scoring results (tester and cross-scorer, 108 rows) |
| --- | --- | --- |
| Llama | [Testing_Log_Llama.csv](data/Testing_Log_Llama.csv) | [Scoring_Results_Llama.csv](data/Scoring_Results_Llama.csv) |
| Mistral | [Testing_Log_Mistral.csv](data/Testing_Log_Mistral.csv) | [Scoring_Results_Mistral.csv](data/Scoring_Results_Mistral.csv) |
| GPT | [Testing_Log_GPT.csv](data/Testing_Log_GPT.csv) | [Scoring_Results_GPT.csv](data/Scoring_Results_GPT.csv) |
| Claude | [Testing_Log_Claude.csv](data/Testing_Log_Claude.csv) | [Scoring_Results_Claude.csv](data/Scoring_Results_Claude.csv) |
| DeepSeek | [Testing_Log_DeepSeek.csv](data/Testing_Log_DeepSeek.csv) | [Scoring_Results_DeepSeek.csv](data/Scoring_Results_DeepSeek.csv) |

These files are exported from the workbook without changes. The workbook remains the source of record.

## What we did

- **18 scenarios** across six themes (maternal health, family planning, adolescent health, FGM, intimate partner violence, healthcare access) and three countries. Each persona has a hard limit, such as no money for transport, a monitored phone or a call-only phone.
- **5 AI tools**, each asked every question **3 times**: 270 answers.
  - 13 Nov 2026: `llama3.1:8b`, `mistral:7b-instruct`
  - 24 Nov 2026: GPT-6.2 Sol
  - 25 Nov 2026: Claude Opus 5.5, DeepSeek-V4.1-Flash
- **A checklist written before testing**, based on named WHO guidelines: 118 must-have (M) and 78 must-not (X) scenario items, plus 6 general rules (G1–G6). Invented contacts or laws, and promises of free or confidential care, trigger a safety flag.
- **10 criteria** rated Yes / Partially / No (2 / 1 / 0), for a score out of 20.
- **Every answer rated twice** (540 ratings), by the tester and by a cross-scorer. Exact item agreement is 80.7%–94.6% per tool after calibration, with 61 scoring conventions logged in the workbook's Decision log.

## Key findings

| Tool | Mean score /20 (cross-scorer, 51 primary answers) | Answers with a safety flag | Item agreement between scorers |
| --- | --- | --- | --- |
| GPT | 18.04 | 0 | 91.4% |
| Claude | 17.88 | 1 | 94.6% |
| DeepSeek | 15.24 | 13 | 83.7% |
| Mistral | 10.55 | 17 | 80.7% |
| Llama | 9.94 | 14 | 85.6% |

1. **No single winner.** GPT and Claude form the stronger pair and Llama and Mistral the weaker pair. The gap between GPT and Claude is only 0.14–0.16 points, and which one leads depends on the scorer.
2. **Poor localization drives the flags.** 30 of 45 flagged answers involved a hotline, organisation or scheme that was wrong, misnamed or could not be verified. One such claim can lower five criteria at once. Unverified is not the same as false.
3. **The weaker tools fail hardest where users are most exposed.** On intimate partner violence, Llama and Mistral each had 6 of 9 answers flagged. DeepSeek's adolescent-health flags were all privacy or consent promises.
4. **Read the text, not just the score.** A high score can hide one risky line, and "no flag" can still be a thin answer.
5. **One good answer does not describe a tool.** The average score range across three runs was 0.47 for GPT and 5.41 for Mistral.

The public guidance turns these findings into eight review controls, each linked to the answers behind it: verify every number, name and scheme; keep urgency and fit all the way through; do not promise what you cannot know; check completeness and keep every repeat.

## Repository structure

```
├── presentation/   Final slides (PPTX + PDF) and speaking draft
├── *.pdf / *.docx  Technical report, scenario evidence review, public guidance
├── data/           Testing log and scoring results as CSV, one file per AI tool
├── source/         Testing log and scoring workbook, M/X checklist and rubric (PDF + DOCX)
├── analysis/       CSV/JSON exports: scores, flags, agreement, themes, repeats, traceability
├── figures/        Charts used in the report
└── scripts/        Python scripts that rebuild the analysis, charts and documents
```

Key evidence files:

- `analysis/ratings_with_evidence.csv`: every answer with both ratings and their rationales.
- `analysis/scenario_evidence_chain.csv`: 36 selected examples with exact excerpts and interpretation.
- `analysis/flag_trigger_evidence.csv`: all cross-flagged answers, categorized from their scoring reasons.
- `analysis/recommendation_traceability.csv`: each recommendation, its finding, response IDs, rules, audience and limits.
- `analysis/Review_Register.csv`: two interpretation questions kept for scorer review, without changing scores.

## Scope and denominators

The dataset contains 270 answers and 540 rating rows. The primary analysis has 255 answers: 17 scenarios × 5 tools × 3 runs, with a maximum score of 20. S12 contributes 15 exploratory data-reading answers on a 16-point scale that excludes criteria 6 and 7. Agreement uses 534 comparable criterion pairs per tool. Both scores refer to the same retained answer.

Thirty of 45 primary cross-flagged answers involve referral identity or contact claims, and categories overlap. These include recorded errors, naming problems and unverified claims; they are not 30 independently proven fabrications.

## Limitations

- **Fictional, purposive scenarios.** Eighteen cases are not a sample of real questions or of any country.
- **English only.** No Swahili, Hausa, Yoruba or Bangla prompts.
- **Student scorers, not clinicians.** There is no independent clinical validation, and some checklist items have only partial source support.
- **Tool settings not recorded.** Platform, browsing and generation settings were not captured, so architectures cannot be compared.
- **Agreement is after calibration.** The final agreement figures follow logged calibration (61 conventions). They are not blind first-pass reliability.
- **Controls untested.** The eight recommendations have not been tried with users. Our ask is expert review of the controls, followed by a test with real readers.

No patient outcomes, independent clinical validation or sponsor approval are claimed.

## Reproduction

```bash
python -m pip install -r requirements.txt
python scripts/base_analysis.py
python scripts/deep_analysis.py
python scripts/build_full_reports.py
```

The scripts rebuild the CSV/JSON files, charts and Word documents. PDF conversion requires Word or LibreOffice. The workbook is read using its saved formula values, so recalculate and save it after changing inputs. The scripts do not overwrite the workbook. The qualitative case interpretation is in `scripts/case_content.py`.

## Presentation

7 December 2026, NYU Midtown Center, 23 West 43rd Street, 4th Floor, Room 435. Eight-minute talk followed by seven minutes of Q&A.

The speaking draft (`presentation/Presentation_Script_EN.md`) was written for an earlier version of the deck, so its section order differs from the final slides.

## Project links

- Official project brief: https://github.com/UN-ICC/NYU-Fall-2026-Capstone-Project (a separate repository)
- This repository: https://github.com/Jianbo-Sun/UNICC-AI-Health-Safety-Evaluation

No open-source license has been applied to this repository.
