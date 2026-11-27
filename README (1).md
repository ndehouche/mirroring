# Human–AI mirroring study data and materials

This repository contains a de-identified quantitative dataset for 76 survey responses: 44 in the mirroring condition and 32 in the no-mirroring condition. It includes condition, age, and responses to Q5–Q15.

## Files

- `data/responses_quantitative_deidentified.csv`: respondent-level data.
- `data/item_response_frequencies.csv`: item response counts and percentages by condition.
- `docs/codebook.md`: variable definitions and data-handling details.
- `scripts/reproduce_item_frequencies.py`: script to recreate the frequency table.

## Age correction

One respondent in the mirroring condition had age 17 in the export. The author confirmed this was a typo and instructed that it be corrected to 18 before release. The correction is applied in the respondent-level CSV and reflected below. No other responses were changed.

| Age | Mirroring (n=44) | No mirroring (n=32) | Total |
|---:|---:|---:|---:|
| 18 | 12 | 2 | 14 |
| 19 | 6 | 6 | 12 |
| 20 | 16 | 12 | 28 |
| 21 | 5 | 7 | 12 |
| 22 | 3 | 3 | 6 |
| 23 | 0 | 1 | 1 |
| 24 | 1 | 1 | 2 |
| 28 | 1 | 0 | 1 |

## Data handling

The CSV excludes timestamps, gender, year level, major, and open-text responses. Q5–Q15 responses are preserved as recorded, including cells with multiple selected options. Blank item responses remain blank. The age correction does not change the item-frequency table.

The full survey-platform instrument and exact response-option instructions are not included in these five files. Add them separately if the journal requires the complete instrument. Before release, check that the consent and ethics terms permit public sharing of respondent-level records.
