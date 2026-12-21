# IELTS Writing Scoring Benchmark: five platforms on 97 official responses

[简体中文](README.zh-CN.md)

This dataset records the overall Band that five IELTS Writing scoring platforms gave to 97 IELTS Writing responses whose official overall Band has been published by IELTS.org, the Official IELTS Practice Materials or Cambridge IELTS. Every per-response score is here, so every figure in our [benchmark article](https://ieltswritingpractice.app/blog/ielts-writing-scoring-accuracy-benchmark/) can be checked and recomputed.

It is published by [IELTS Writing Practice](https://ieltswritingpractice.app/), which is one of the five platforms compared. We publish the score for every response so that readers do not have to take our summary on trust.

## December 2026 update

In December 2026 we updated IELTS Writing Practice and tested it again three times on the same 97 responses. We also tested IELTSWritingChecker.org again three times, and ChatGPT once with the same prompt as in August. Engnovate and Writing9 keep their August scores. The script recomputes every figure in the article.

These are the figures on all 97 responses after the update:

| Platform | Mean absolute error | Signed bias | Within 0.5 Band | Within 1.0 Band | More than 1.0 Band off |
|---|---|---|---|---|---|
| IELTS Writing Practice (mean of 3 runs) | 0.47 | -0.03 | 77.7% (75.33/97) | 94.5% (91.67/97) | 5.33 |
| IELTSWritingChecker.org (mean of 3 runs) | 0.49 | -0.19 | 79.0% (76.67/97) | 92.1% (89.33/97) | 7.67 |
| ChatGPT (December) | 0.71 | -0.63 | 58.8% (57/97) | 85.6% (83/97) | 14 |
| Engnovate (August) | 0.94 | -0.86 | 39.2% (38/97) | 73.2% (71/97) | 26 |
| Writing9 (August) | 1.72 | -1.58 | 19.6% (19/97) | 35.1% (34/97) | 63 |

The IELTS Writing Practice and IELTSWritingChecker.org figures are means of three runs, so some counts are fractions. For example, 75.33 for IELTS Writing Practice means 75, 73 and 78 responses were within 0.5 Band in the three runs.

IELTS Writing Practice's mean absolute error minus IELTSWritingChecker.org's is now -0.015 Band, with a 95% paired-bootstrap interval of -0.079 to +0.048. The interval still includes 0, so this sample cannot separate the two. The full December breakdown is in [`results/metrics.md`](results/metrics.md).

The update adds seven columns to `data/scores.csv`. All earlier columns are unchanged. The first IELTSWritingChecker.org run was on 30 November 2026; it is grouped with the December runs. The three IELTSWritingChecker.org columns were added on 21 December 2026.

| New column | Meaning |
|---|---|
| `ieltswritingchecker_org_2026_12_run1` | Overall Band from IELTSWritingChecker.org in run 1 of 3 |
| `ieltswritingchecker_org_2026_12_run2` | Overall Band from IELTSWritingChecker.org in run 2 of 3 |
| `ieltswritingchecker_org_2026_12_run3` | Overall Band from IELTSWritingChecker.org in run 3 of 3 |
| `ielts_writing_practice_2026_12_run1` | Overall Band from IELTS Writing Practice in the first December 2026 run |
| `ielts_writing_practice_2026_12_run2` | Overall Band from IELTS Writing Practice in the second December 2026 run |
| `ielts_writing_practice_2026_12_run3` | Overall Band from IELTS Writing Practice in the third December 2026 run |
| `chatgpt_2026_12` | Overall Band from ChatGPT in December 2026 |

## Results on all 97 responses: August 2026

| Platform | Mean absolute error | Signed bias | Within 0.5 Band | Within 1.0 Band | More than 1.0 Band off |
|---|---|---|---|---|---|
| IELTS Writing Practice | 0.53 | -0.27 | 74.2% (72/97) | 93.8% (91/97) | 6 |
| IELTSWritingChecker.org | 0.57 | -0.38 | 70.1% (68/97) | 86.6% (84/97) | 13 |
| ChatGPT | 0.88 | -0.85 | 46.4% (45/97) | 76.3% (74/97) | 23 |
| Engnovate | 0.94 | -0.86 | 39.2% (38/97) | 73.2% (71/97) | 26 |
| Writing9 | 1.72 | -1.58 | 19.6% (19/97) | 35.1% (34/97) | 63 |

In August, the difference between IELTS Writing Practice and IELTSWritingChecker.org was within sampling noise: IELTS Writing Practice's mean absolute error minus IELTSWritingChecker.org's is -0.036 Band, with a 95% paired-bootstrap interval of -0.119 to +0.046. Both are clearly closer to the official Band than ChatGPT, Engnovate and Writing9. Breakdowns by task, module, source and the Cambridge IELTS 20 and 21 subset, plus every pairwise comparison, are in [`results/metrics.md`](results/metrics.md) for both August and December.

## Contents

| Path | What it is |
|---|---|
| `data/scores.csv` | One row per response: source, locator, official Band and each platform's Band (August and December 2026) |
| `scripts/compute_metrics.py` | Recomputes every metric from the CSV (Python 3, standard library only) |
| `results/metrics.md`, `results/metrics.json` | Output of the script |

To reproduce the results:

```bash
python3 scripts/compute_metrics.py
```

## Columns in `data/scores.csv`

| Column | Meaning |
|---|---|
| `response_id` | Stable identifier for the response |
| `source` | Publication containing the response and its official Band |
| `locator` | Where to find the response in that publication |
| `source_url` | Official download link, where the publisher provides one |
| `module` | Academic or General Training |
| `task` | Task 1 or Task 2 |
| `recent_cambridge_20_21` | `yes` for the 32 responses from Cambridge IELTS 20 and 21 |
| `official_band` | Published official overall Band, which every platform is compared with |
| `ielts_writing_practice`, `ieltswritingchecker_org`, `chatgpt`, `engnovate`, `writing9` | Overall Band returned by each platform |
| `writing9_displayed` | Writing9's score as recorded, with `<4` where it displayed a score below 4; `<4` is scored as 3.5 in the `writing9` column |
| `ielts_writing_practice_2026_12_run1`, `_run2`, `_run3` | Overall Band from IELTS Writing Practice in each of its three December 2026 runs |
| `ieltswritingchecker_org_2026_12_run1`, `_run2`, `_run3` | Overall Band from IELTSWritingChecker.org in each of its three runs (30 November to 21 December 2026) |
| `chatgpt_2026_12` | Overall Band from ChatGPT in December 2026 |

The columns without a date hold the August 2026 scores.

## The 97 responses

| Source | Responses |
|---|---|
| IELTS.org Academic Writing sample tasks (2023) | 12 |
| IELTS.org General Training Writing sample tasks (2023) | 11 |
| IELTS.org computer-delivered Academic Writing samples | 4 |
| Official IELTS Practice Materials Volume 1 | 10 |
| Official IELTS Practice Materials Volume 2 | 10 |
| Cambridge IELTS 18 Academic | 2 |
| Cambridge IELTS 19 Academic | 8 |
| Cambridge IELTS 19 General Training | 8 |
| Cambridge IELTS 20 Academic | 8 |
| Cambridge IELTS 20 General Training | 8 |
| Cambridge IELTS 21 Academic | 8 |
| Cambridge IELTS 21 General Training | 8 |
| **Total** | **97** (Task 1: 51, Task 2: 46; Academic: 54, General Training: 43) |

The responses, questions, task visuals and examiner comments belong to their publishers and are not included. Use the `source` and `locator` columns to find each one.

## Method

- **Official score.** Each response's published official overall Band. Criterion scores are not compared.
- **Collection.** Every score was given for the response together with its question. The Task 1 visual was supplied wherever the platform accepted it. The August columns hold one recorded score per response per platform, collected no later than 30 August 2026. The December 2026 columns hold three scores per response from IELTS Writing Practice, three from IELTSWritingChecker.org and one from ChatGPT. Question and response texts were transcribed from the sources, so small transcription differences between platforms are possible.
- **Matching.** The Writing9 and Engnovate scores were recorded in a sheet ordered by source, with book, test and task given only for Cambridge IELTS 20 and 21. The other rows were matched to response IDs by that source order, which the person who recorded the sheet confirmed is the order of the source materials; every row's task and official Band agree with the match.
- **Writing9.** Its public workflow did not accept the Academic Task 1 visual. When it displayed `<4`, the score is recorded as 3.5, the top of the displayed range.
- **Measures.** Signed error = platform Band minus official Band. Mean absolute error is the mean of the absolute errors and signed bias is the mean signed error. Within 0.5 and within 1.0 are inclusive. Pairwise differences use a paired bootstrap with 10,000 resamples and a fixed seed.
- **December figures.** Each IELTS Writing Practice and IELTSWritingChecker.org figure is the mean of the values from three runs. In the paired comparisons, their error on a response is the mean of the three absolute errors on that response; the mean of these per-response values equals the mean absolute error. ChatGPT uses `chatgpt_2026_12`. Engnovate and Writing9 use their August scores.

## Limitations

- 97 responses is a small sample. Differences smaller than about 0.1 Band of mean absolute error cannot be told apart reliably; see the intervals in `results/metrics.md`.
- In August each platform scored each response once. In December IELTS Writing Practice and IELTSWritingChecker.org scored each response three times and ChatGPT once. Repeated scoring can give different results.
- The August scores show each platform as it was up to 30 August 2026. The December scores show IELTS Writing Practice, IELTSWritingChecker.org and ChatGPT in December 2026. Engnovate and Writing9 were not tested again and may have changed since.
- Older published responses may appear in model training data. The Cambridge IELTS 20 and 21 subset reduces this risk but cannot rule it out.
- Automated scores are estimates, not official IELTS results.

## Licence and citation

The data (`data/`, `results/`) is released under [CC BY 4.0](LICENSE-DATA) and the code under the [MIT licence](LICENSE-CODE). Please cite:

> IELTS Writing Practice (2026). *IELTS Writing Scoring Benchmark: five platforms on 97 official responses* (version 3, December 2026 update; version 1 scores collected by 30 August 2026). https://ieltswritingpractice.app/blog/ielts-writing-scoring-accuracy-benchmark/

Questions and corrections: support@ieltswritingpractice.app
