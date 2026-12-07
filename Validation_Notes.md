# English Edition Validation

- Confirmed that the source workbook's data, ratings and formulas are unchanged (see the final-release note below).
- Confirmed that all 540 rating rows, original responses and scoring reasons match the preceding full analysis package.
- Confirmed unchanged numerical comparison exports, 36 exact evidence quotations and eight linked recommendations.
- Checked all packaged text, Word content, spreadsheet content and PDF text for Chinese-character residue; none was found.
- Rendered the three deliverable documents and two English source editions and reviewed their page layouts.
- The report has 12 pages, the scenario review 19 pages, and Public Guidance four pages.
- Source checklist support statuses and unresolved interpretation questions are retained. Language and format checks do not constitute clinical validation.

Original workbook SHA-256 (before the title change): `c2f5255f722041de07e21880c564f15e8ad758bc238b5fc5f2300fc9d3b09855`

## Final release note (6 December 2026)

- Removed an outdated team label. The workbook was renamed to `source/UNICC_5AI_TestingLog_and_Results_Corrected.xlsx`, and only the title text of two sheets was changed. The same label was removed from the title or footer lines of the public guidance, the scenario review, the checklist and the rubric.
- Regenerated the public guidance and scenario review PDFs from the edited DOCX files. Page counts (4 and 19) and all other text are unchanged.
- Re-ran `scripts/base_analysis.py` against the renamed workbook. All analysis exports were reproduced unchanged.
- Added the final presentation (`presentation/`).

Current workbook SHA-256: `a2b8bdec101f6f54e9e53d1304e531b7ee5ecbbf69204df788f01b38f380dcd4`
