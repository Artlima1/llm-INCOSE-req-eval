# RQ2: Rule difficulty and error analysis

This file complements [R27](R27_error_analysis.md) and [R3](R3_error_analysis.md). It uses the existing zero-shot Haiku results (model recorded in the metrics: `anthropic:claude-haiku-5-5`). No experiments were rerun, and no dataset labels or model predictions were changed.

## Sources

- File 1: [metrics.json](../zero_shot_final_results/zero_shot_file1/metrics.json).
- Original requirements: [metrics.json](../zero_shot_final_results/zero_shot_originals/metrics.json), [predictions.csv](../zero_shot_final_results/zero_shot_originals/predictions.csv), [report.md](../zero_shot_final_results/zero_shot_originals/report.md).
- Rewritten requirements: [metrics.json](../zero_shot_final_results/zero_shot_rewrites/metrics.json), [predictions.csv](../zero_shot_final_results/zero_shot_rewrites/predictions.csv), [report.md](../zero_shot_final_results/zero_shot_rewrites/report.md).
- INCOSE, _Guide to Writing Requirements_, v4 (July 2023), relevant sections R10, R16, R32, R33 and R34.

## 1. Ranking

A positive label means the requirement violates the rule. For each matching rule label, TP, FP, FN and TN were summed across the datasets where the label occurs. Precision = TP/(TP+FP), recall = TP/(TP+FN), pooled F1 = 2TP/(2TP+FP+FN), and support = TP+FN. Combined labels (R7/R8 and R12/R13/R14) were not merged with individual labels.

For the main comparison, a minimum of 10 annotated violations per label was used to reduce the influence of rare violations. This exploratory cutoff leaves 18 of 32 labels. The full ranking remains below, including low-support rules. The 75 originals and 75 rewrites have matching requirement IDs; they are paired instances, not independent samples. Undefined positive-class metrics are shown as dashes (the evaluator uses 0 in these cases).

| Rule label  | Datasets | Checks | Positive support |  TP |  FP |  FN |  TN | Precision % | Recall % |  F1 % | Eligible rank |
| ----------- | -------: | -----: | ---------------: | --: | --: | --: | --: | ----------: | -------: | ----: | ------------: |
| R16         |        2 |    150 |               21 |  21 |   1 |   0 | 128 |       95.45 |   100.00 | 97.67 |             1 |
| R22         |        1 |     30 |                4 |   3 |   0 |   1 |  26 |      100.00 |    75.00 | 85.71 |             — |
| R9          |        3 |    180 |                6 |   4 |   0 |   2 | 174 |      100.00 |    66.67 | 80.00 |             — |
| R10         |        2 |    150 |               25 |  19 |   8 |   6 | 117 |       70.37 |    76.00 | 73.08 |             2 |
| R32         |        2 |    150 |               13 |  12 |   8 |   1 | 129 |       60.00 |    92.31 | 72.73 |             3 |
| R7          |        1 |     30 |                6 |   5 |   3 |   1 |  21 |       62.50 |    83.33 | 71.43 |             — |
| R7/R8       |        2 |    150 |               33 |  33 |  35 |   0 |  82 |       48.53 |   100.00 | 65.35 |             4 |
| R15         |        2 |    150 |               17 |  10 |   4 |   7 | 129 |       71.43 |    58.82 | 64.52 |             5 |
| R6          |        3 |    180 |                7 |   5 |   4 |   2 | 169 |       55.56 |    71.43 | 62.50 |             — |
| R2          |        3 |    180 |               22 |  21 |  25 |   1 | 133 |       45.65 |    95.45 | 61.76 |             6 |
| R17         |        2 |    150 |                3 |   3 |   4 |   0 | 143 |       42.86 |   100.00 | 60.00 |             — |
| R24         |        2 |    150 |                9 |   7 |   9 |   2 | 132 |       43.75 |    77.78 | 56.00 |             — |
| R12/R13/R14 |        2 |    150 |               18 |   9 |   8 |   9 | 124 |       52.94 |    50.00 | 51.43 |             7 |
| R21         |        2 |    150 |                5 |   5 |  10 |   0 | 135 |       33.33 |   100.00 | 50.00 |             — |
| R20         |        2 |    150 |                9 |   3 |   0 |   6 | 141 |      100.00 |    33.33 | 50.00 |             — |
| R1          |        2 |    150 |               25 |  19 |  33 |   6 |  92 |       36.54 |    76.00 | 49.35 |             8 |
| R18         |        3 |    180 |               23 |  12 |  17 |  11 | 140 |       41.38 |    52.17 | 46.15 |             9 |
| R19         |        2 |    150 |               16 |  14 |  33 |   2 | 101 |       29.79 |    87.50 | 44.44 |            10 |
| R35         |        3 |    180 |               21 |  13 |  25 |   8 | 134 |       34.21 |    61.90 | 44.07 |            11 |
| R5          |        2 |    150 |               11 |  10 |  26 |   1 | 113 |       27.78 |    90.91 | 42.55 |            12 |
| R28         |        2 |    150 |                5 |   4 |  11 |   1 | 134 |       26.67 |    80.00 | 40.00 |             — |
| R34         |        3 |    180 |               31 |  31 |  97 |   0 |  52 |       24.22 |   100.00 | 38.99 |            13 |
| R31         |        3 |    180 |               13 |   7 |  18 |   6 | 149 |       28.00 |    53.85 | 36.84 |            14 |
| R26         |        3 |    180 |               14 |   9 |  31 |   5 | 135 |       22.50 |    64.29 | 33.33 |            15 |
| R33         |        3 |    180 |               19 |  13 |  68 |   6 |  93 |       16.05 |    68.42 | 26.00 |            16 |
| R38         |        2 |    150 |                9 |   9 |  68 |   0 |  73 |       11.69 |   100.00 | 20.93 |             — |
| R3          |        3 |    180 |               34 |   5 |   9 |  29 | 137 |       35.71 |    14.71 | 20.83 |            17 |
| R11         |        3 |    180 |                6 |   4 |  48 |   2 | 126 |        7.69 |    66.67 | 13.79 |             — |
| R27         |        3 |    180 |               13 |   3 |  62 |  10 | 105 |        4.62 |    23.08 |  7.69 |            18 |
| R23         |        2 |    150 |                6 |   1 |  21 |   5 | 123 |        4.55 |    16.67 |  7.14 |             — |
| R8          |        1 |     30 |                0 |   0 |   0 |   0 |  30 |           — |        — |     — |             — |
| R40         |        1 |     30 |                0 |   0 |   0 |   0 |  30 |           — |        — |     — |             — |

R16, R10 and R32 are the highest-ranked eligible labels. R27, R3 and R33 are the lowest-ranked eligible labels. R34 is included separately because it has the most false positives (97). R23 (6 positives, F1 7.14%), R11 (6, 13.79%), R38 (9, 20.93%), R22 (4, 85.71%) and R9 (6, 80.00%) are informative, but have fewer positive examples.

## 2. Error coding

The tables cover 178 misclassifications for R33, R34, R16, R10 and R32 in the originals and rewrites. File 1 contributes to the quantitative ranking but has no prediction-level explanations in the available results. Each error was assigned one primary category based on the stated model explanation; the categories are AI-assisted qualitative coding, not new ground-truth labels. They can overlap conceptually, and some disagreements may reflect annotation ambiguity. No independent adjudication was performed.

The case-index tables in Section 4 contain the exact dataset, requirement ID, rule, error type and category. Use the corresponding predictions.csv to retrieve the original explanation and report.md for the requirement text. Raw explanations are deliberately not duplicated here.

### R33: Range of Values

64 false positives and five false negatives. The two most common false-positive categories are A and B (48/64): vague performance criteria and demands for additional quantities. An original concentration-limit example is directly discussed in the INCOSE guide (p. 106). The four rewritten time-limit cases remain unresolved because the guide permits one-sided bounds.

| Error | Category | Description                                                                                 | Originals | Rewrites | Total |
| ----- | -------- | ------------------------------------------------------------------------------------------- | --------: | -------: | ----: |
| FP    | A        | Vague or unquantified performance/quality criterion                                         |        21 |        4 |    25 |
| FP    | B        | Additional quantity or range demanded for functional, environmental, or categorical wording |        14 |        9 |    23 |
| FP    | C        | Existing numerical bound/resolution/tolerance rejected or additional ranges demanded        |         2 |        6 |     8 |
| FP    | D        | External reference or comparative target treated as insufficient                            |         0 |        3 |     3 |
| FP    | E        | Unresolved numerical placeholder or missing literal                                         |         2 |        1 |     3 |
| FP    | F        | Existing bound rejected due to hedging                                                      |         1 |        1 |     2 |
| FN    | G        | Limit-to-exact-value accepted as upper bound (guide directly identifies this example)       |         1 |        0 |     1 |
| FN    | H        | Explicit time limit accepted despite violation label; exact label rationale unresolved      |         0 |        4 |     4 |

### R34: Measurable Performance

85 false positives and no false negatives were available for coding. Categories A and D account for 56/85 cases; a recurring issue is requiring numerical targets for functional, design, or referenced constraints. Across all three datasets the rule detected 31/31 annotated violations but generated 97 false positives.

| Error | Category | Description                                                                                                     | Originals | Rewrites | Total |
| ----- | -------- | --------------------------------------------------------------------------------------------------------------- | --------: | -------: | ----: |
| FP    | A        | Functional/behavioral or binary verification treated as missing performance target                              |        19 |       20 |    39 |
| FP    | B        | Qualitative quality criterion or environmental condition treated as missing metric                              |        10 |        8 |    18 |
| FP    | C        | Numeric/placeholder target, precision defect or hedge treated as R34 violation                                  |         7 |        2 |     9 |
| FP    | D        | Design, interface, documentation, certification, or referenced constraint criticized for missing numeric metric |         7 |       10 |    17 |
| FP    | E        | Malformed or incomplete statement criticized for missing performance target                                     |         2 |        0 |     2 |

### R16: Use of not

21 true positives and one false positive across the two datasets on which R16 was evaluated. The only false positive was attributed to literal negation.

| Error | Category | Description                                                 | Originals | Rewrites | Total |
| ----- | -------- | ----------------------------------------------------------- | --------: | -------: | ----: |
| FP    | A        | Literal presence of not applied despite non-violation label |         1 |        0 |     1 |

### R10: Superfluous Infinitives

19 true positives, eight false positives and six false negatives. All six missed violations involve the model accepting a non-canonical construction or listed variant as necessary or outside the listed forms; all eight false positives flag a canonical or similar phrase.

| Error | Category | Description                                                                 | Originals | Rewrites | Total |
| ----- | -------- | --------------------------------------------------------------------------- | --------: | -------: | ----: |
| FN    | A        | Non-canonical infinitive or listed variant accepted as necessary/not listed |         5 |        1 |     6 |
| FP    | B        | Canonical or similar phrase detected despite non-violation label            |         1 |        7 |     8 |

### R32: Universal Qualification

12 true positives, eight false positives and one false negative. The false positives involve interpreting all or any as universal quantifiers; the false negative concerns every, which is not listed explicitly in the short definition.

| Error | Category | Description                                                             | Originals | Rewrites | Total |
| ----- | -------- | ----------------------------------------------------------------------- | --------: | -------: | ----: |
| FN    | A        | Every accepted because not among listed words                           |         1 |        0 |     1 |
| FP    | B        | All interpreted as universal quantification despite non-violation label |         2 |        2 |     4 |
| FP    | C        | Any interpreted as universal quantification despite non-violation label |         2 |        2 |     4 |

## 3. Illustrative cases

- **R33, Rewrites, FP** — `08b8f14e-93da-4b86-ae85-74dbae5ddca6`. A functional charting requirement was classified as a range-of-values violation because actual and assumed times lack bounds.
- **R33, Originals, FN** — `ac296c93-8331-4d89-9a2d-a3599c675c26`. The explanation interprets the stated concentration as a maximum. The guide identifies this example as unacceptable, in part because a range is unspecified.
- **R34, Rewrites, FP** — `32a9991f-8a93-4860-96d1-de886d2f592a`. The model demands a numerical performance target for a display-format requirement.
- **R16, Originals, FP** — `71964fa7-ddce-4a32-9dfd-de713cef65e4`. Both versions contain the phrase are not available. The original annotation is compliant and the rewrite is labeled a violation. The model flags both.
- **R10, Originals, FN** — `7b90354f-af26-473d-972b-9d788936e520`. This case is labeled a violation in both versions. The model accepts the original available-to construction but flags the rewritten version.
- **R32, Originals, FN** — `54125dc3-2e28-4f9f-bee6-97118e6271c2`. The model accepts every because it is not among the three listed quantifiers.

Two additional observations warrant caution:

- R34 / Originals / `6a0f4726-3266-4da0-8f6d-d60add0fb4dd`: the explanation says the core intent is largely met, but the recorded prediction is a violation.
- R32 / `3fe08bf9-c531-48ec-8897-41e5b79be2e6`: both versions retain all its functional requirements, yet the original is labeled a violation and the rewrite compliant. The model flags both. The annotation rationale is unresolved.

For the three higher-performing rules, the explanations show recognizable wording: all 21 R16 true-positive explanations identify negation or its contraction; most of the 19 R10 true-positive explanations cite able-to or capable-of patterns; all 12 R32 true-positive explanations identify all or any used universally. These observations describe model explanations, not an independently proven internal mechanism.

## 4. Misclassification index

The category codes refer to the tables in Section 2. Each row represents one (dataset, requirement ID, rule) check. FP = expected compliant, predicted violation. FN = expected violation, predicted compliant.

### R33

| Dataset   | Requirement ID                         | Error | Category |
| --------- | -------------------------------------- | ----- | -------- |
| Originals | `54125dc3-2e28-4f9f-bee6-97118e6271c2` | FP    | B        |
| Originals | `c7efefce-883a-4740-a43e-d302fa89d58e` | FP    | A        |
| Originals | `1f287860-3f01-487f-a2c7-10096664a147` | FP    | A        |
| Originals | `e5069573-c237-468f-b452-f70083d39393` | FP    | A        |
| Originals | `7b90354f-af26-473d-972b-9d788936e520` | FP    | A        |
| Originals | `cca06278-76b2-421e-a6ac-15bcf0e7c40a` | FP    | B        |
| Originals | `df6298aa-b108-4ac0-bf73-3d6b883dadf5` | FP    | A        |
| Originals | `ccf3541e-cc42-4905-b8fd-0441131f15ff` | FP    | A        |
| Originals | `9ff2d065-4aac-4fad-bec1-fef28b461e5a` | FP    | B        |
| Originals | `333a1916-740b-447d-bd84-2e62ed8b067e` | FP    | B        |
| Originals | `6a12dc57-f406-410b-b5ba-a1226e449bc0` | FP    | B        |
| Originals | `ff99f5f9-f313-40de-b210-8d76ebd36c7c` | FP    | C        |
| Originals | `08c3a101-4c73-4a3d-b860-d196c363c88e` | FP    | B        |
| Originals | `68d19f97-e3dc-4de6-8655-257aa70abe28` | FP    | A        |
| Originals | `cd3e21de-1949-4536-a155-17c89b6ec6e9` | FP    | A        |
| Originals | `39f61d05-0b60-4770-b765-7c6dff722a72` | FP    | B        |
| Originals | `50bdac20-536a-40be-94ea-3c421cf97bda` | FP    | A        |
| Originals | `a10ef9da-d244-4769-9b57-cf5624ef9f75` | FP    | A        |
| Originals | `ec8b15c1-5ca6-4c3d-b039-5a377fbc2e46` | FP    | A        |
| Originals | `a5399c8c-6f12-47ae-905c-f48711427dbb` | FP    | A        |
| Originals | `0b0fdd7d-06f6-46f7-b042-cf0fdb6b1a57` | FP    | A        |
| Originals | `93652f3e-a880-407d-b83a-1b4cef84fb64` | FP    | A        |
| Originals | `3fe08bf9-c531-48ec-8897-41e5b79be2e6` | FP    | B        |
| Originals | `93bb20dd-e53d-468c-b352-7808f479b781` | FP    | A        |
| Originals | `8919afd1-db7d-4c8b-b3ba-3e2c8266323f` | FP    | B        |
| Originals | `3c26d659-da87-4a37-b2f9-94dc529632ca` | FP    | A        |
| Originals | `bee79059-bbfc-486c-b801-6807b5264cc1` | FP    | A        |
| Originals | `f2665b26-dcca-4dd2-b639-6483dcf3d894` | FP    | A        |
| Originals | `f9481c2f-7518-4a29-96e6-f7420f3fa559` | FP    | A        |
| Originals | `f7a30de6-d74b-4e1f-9765-2f4477524b0d` | FP    | B        |
| Originals | `7de38575-1ad5-4ee1-ba69-324abebfb356` | FP    | B        |
| Originals | `98f1da4e-22de-4c43-b2a4-735f61b8a4c7` | FP    | C        |
| Originals | `704b0f74-1b2a-4535-ad70-babe943844eb` | FP    | A        |
| Originals | `9aa6617f-0eb3-4a3e-8a97-a67b1e93bdfa` | FP    | A        |
| Originals | `27fc318e-bef6-4fcc-8baf-bb8e3c824be2` | FP    | B        |
| Originals | `73140c6c-faa9-448d-bf97-15b583feda2f` | FP    | F        |
| Originals | `8b2b39d1-bbe5-4ddd-86ed-27a0c6ef833d` | FP    | E        |
| Originals | `463a9ef1-2dae-464a-b37f-a3a1d337638c` | FP    | E        |
| Originals | `ac296c93-8331-4d89-9a2d-a3599c675c26` | FN    | G        |
| Originals | `6d3e23e3-9c81-4773-a891-33561bd2a2f5` | FP    | B        |
| Originals | `08b8f14e-93da-4b86-ae85-74dbae5ddca6` | FP    | B        |
| Rewrites  | `08b8f14e-93da-4b86-ae85-74dbae5ddca6` | FP    | B        |
| Rewrites  | `08c3a101-4c73-4a3d-b860-d196c363c88e` | FP    | C        |
| Rewrites  | `1271d77a-7f81-4d02-86c1-c08b2c9d15d8` | FP    | C        |
| Rewrites  | `1910de0a-054a-407d-b782-ae3ade769935` | FP    | B        |
| Rewrites  | `1f287860-3f01-487f-a2c7-10096664a147` | FP    | A        |
| Rewrites  | `27fc318e-bef6-4fcc-8baf-bb8e3c824be2` | FP    | B        |
| Rewrites  | `32a9991f-8a93-4860-96d1-de886d2f592a` | FP    | B        |
| Rewrites  | `333a1916-740b-447d-bd84-2e62ed8b067e` | FP    | B        |
| Rewrites  | `3c26d659-da87-4a37-b2f9-94dc529632ca` | FN    | H        |
| Rewrites  | `463a9ef1-2dae-464a-b37f-a3a1d337638c` | FN    | H        |
| Rewrites  | `50bdac20-536a-40be-94ea-3c421cf97bda` | FN    | H        |
| Rewrites  | `54125dc3-2e28-4f9f-bee6-97118e6271c2` | FP    | B        |
| Rewrites  | `68d19f97-e3dc-4de6-8655-257aa70abe28` | FP    | D        |
| Rewrites  | `6a0f4726-3266-4da0-8f6d-d60add0fb4dd` | FN    | H        |
| Rewrites  | `6d3e23e3-9c81-4773-a891-33561bd2a2f5` | FP    | B        |
| Rewrites  | `704b0f74-1b2a-4535-ad70-babe943844eb` | FP    | C        |
| Rewrites  | `73140c6c-faa9-448d-bf97-15b583feda2f` | FP    | F        |
| Rewrites  | `7b90354f-af26-473d-972b-9d788936e520` | FP    | A        |
| Rewrites  | `8919afd1-db7d-4c8b-b3ba-3e2c8266323f` | FP    | D        |
| Rewrites  | `8b2b39d1-bbe5-4ddd-86ed-27a0c6ef833d` | FP    | E        |
| Rewrites  | `9ff2d065-4aac-4fad-bec1-fef28b461e5a` | FP    | B        |
| Rewrites  | `b989f181-633f-498f-b5a7-aedeadfefe06` | FP    | C        |
| Rewrites  | `cca06278-76b2-421e-a6ac-15bcf0e7c40a` | FP    | B        |
| Rewrites  | `df6298aa-b108-4ac0-bf73-3d6b883dadf5` | FP    | A        |
| Rewrites  | `f2665b26-dcca-4dd2-b639-6483dcf3d894` | FP    | A        |
| Rewrites  | `f7a30de6-d74b-4e1f-9765-2f4477524b0d` | FP    | C        |
| Rewrites  | `f9481c2f-7518-4a29-96e6-f7420f3fa559` | FP    | D        |
| Rewrites  | `ff99f5f9-f313-40de-b210-8d76ebd36c7c` | FP    | C        |

### R34

| Dataset   | Requirement ID                         | Error | Category |
| --------- | -------------------------------------- | ----- | -------- |
| Originals | `54125dc3-2e28-4f9f-bee6-97118e6271c2` | FP    | A        |
| Originals | `a3a1bf3b-0303-4182-be29-22bec454ab59` | FP    | A        |
| Originals | `32c9cbf3-de10-49cb-a968-fa7d699b57c5` | FP    | D        |
| Originals | `a80ba762-6286-470e-97e7-918051509caa` | FP    | A        |
| Originals | `5cdfa5c5-6abf-419f-acb8-468a12616792` | FP    | A        |
| Originals | `650a536c-7913-4866-8ce0-897a70500b0f` | FP    | C        |
| Originals | `8bd18feb-70f6-4cce-9a8b-7bd130a8edf2` | FP    | A        |
| Originals | `1f287860-3f01-487f-a2c7-10096664a147` | FP    | B        |
| Originals | `7b90354f-af26-473d-972b-9d788936e520` | FP    | B        |
| Originals | `cca06278-76b2-421e-a6ac-15bcf0e7c40a` | FP    | A        |
| Originals | `9ff2d065-4aac-4fad-bec1-fef28b461e5a` | FP    | A        |
| Originals | `1910de0a-054a-407d-b782-ae3ade769935` | FP    | D        |
| Originals | `333a1916-740b-447d-bd84-2e62ed8b067e` | FP    | B        |
| Originals | `6a12dc57-f406-410b-b5ba-a1226e449bc0` | FP    | B        |
| Originals | `ffe148e6-4370-4da5-ac1d-50c029645398` | FP    | C        |
| Originals | `08c3a101-4c73-4a3d-b860-d196c363c88e` | FP    | B        |
| Originals | `68d19f97-e3dc-4de6-8655-257aa70abe28` | FP    | B        |
| Originals | `cd3e21de-1949-4536-a155-17c89b6ec6e9` | FP    | C        |
| Originals | `39f61d05-0b60-4770-b765-7c6dff722a72` | FP    | A        |
| Originals | `973a99b9-a002-4e39-b44c-f1f5582935fc` | FP    | A        |
| Originals | `24e2ac56-e6da-42f5-88cd-747a64011592` | FP    | A        |
| Originals | `6a0f4726-3266-4da0-8f6d-d60add0fb4dd` | FP    | C        |
| Originals | `24ae9455-3891-436d-8ffa-98fc1806cba9` | FP    | C        |
| Originals | `93652f3e-a880-407d-b83a-1b4cef84fb64` | FP    | B        |
| Originals | `c22ef4a5-621b-4d1c-a6fc-ff08a23ed2a2` | FP    | B        |
| Originals | `3fe08bf9-c531-48ec-8897-41e5b79be2e6` | FP    | D        |
| Originals | `e1132233-de35-498a-bf75-37143e007ac8` | FP    | B        |
| Originals | `411106c9-ffb5-46ee-9e54-183e7c49f0a1` | FP    | D        |
| Originals | `5ca5b32c-3aef-4c4f-a7d0-4d9e7ba57c27` | FP    | D        |
| Originals | `5a59cbb3-ca26-40ce-a581-6095fb164975` | FP    | D        |
| Originals | `136ae240-4569-446f-95f4-e5acc7ded2a2` | FP    | D        |
| Originals | `f2665b26-dcca-4dd2-b639-6483dcf3d894` | FP    | E        |
| Originals | `f7a30de6-d74b-4e1f-9765-2f4477524b0d` | FP    | B        |
| Originals | `7de38575-1ad5-4ee1-ba69-324abebfb356` | FP    | E        |
| Originals | `32a9991f-8a93-4860-96d1-de886d2f592a` | FP    | A        |
| Originals | `71964fa7-ddce-4a32-9dfd-de713cef65e4` | FP    | A        |
| Originals | `27fc318e-bef6-4fcc-8baf-bb8e3c824be2` | FP    | A        |
| Originals | `73140c6c-faa9-448d-bf97-15b583feda2f` | FP    | C        |
| Originals | `1ee3cc43-1df4-4055-80ac-902da691498f` | FP    | A        |
| Originals | `8b2b39d1-bbe5-4ddd-86ed-27a0c6ef833d` | FP    | C        |
| Originals | `d4cd3e94-67fa-4d58-ad41-48d03a503480` | FP    | A        |
| Originals | `cd99f953-a8da-406b-a1fe-c5b081c25988` | FP    | A        |
| Originals | `a2a32194-c0b0-4166-ba6a-a1a88899c930` | FP    | A        |
| Originals | `6d3e23e3-9c81-4773-a891-33561bd2a2f5` | FP    | A        |
| Originals | `08b8f14e-93da-4b86-ae85-74dbae5ddca6` | FP    | A        |
| Rewrites  | `08b8f14e-93da-4b86-ae85-74dbae5ddca6` | FP    | A        |
| Rewrites  | `090b38fc-1969-4722-8937-89c3ce96b552` | FP    | A        |
| Rewrites  | `136ae240-4569-446f-95f4-e5acc7ded2a2` | FP    | D        |
| Rewrites  | `1910de0a-054a-407d-b782-ae3ade769935` | FP    | D        |
| Rewrites  | `1ee3cc43-1df4-4055-80ac-902da691498f` | FP    | A        |
| Rewrites  | `1f287860-3f01-487f-a2c7-10096664a147` | FP    | B        |
| Rewrites  | `24e2ac56-e6da-42f5-88cd-747a64011592` | FP    | A        |
| Rewrites  | `27fc318e-bef6-4fcc-8baf-bb8e3c824be2` | FP    | A        |
| Rewrites  | `32a9991f-8a93-4860-96d1-de886d2f592a` | FP    | A        |
| Rewrites  | `32c9cbf3-de10-49cb-a968-fa7d699b57c5` | FP    | D        |
| Rewrites  | `333a1916-740b-447d-bd84-2e62ed8b067e` | FP    | B        |
| Rewrites  | `39f61d05-0b60-4770-b765-7c6dff722a72` | FP    | A        |
| Rewrites  | `3fe08bf9-c531-48ec-8897-41e5b79be2e6` | FP    | D        |
| Rewrites  | `411106c9-ffb5-46ee-9e54-183e7c49f0a1` | FP    | D        |
| Rewrites  | `54125dc3-2e28-4f9f-bee6-97118e6271c2` | FP    | A        |
| Rewrites  | `5a59cbb3-ca26-40ce-a581-6095fb164975` | FP    | D        |
| Rewrites  | `5cdfa5c5-6abf-419f-acb8-468a12616792` | FP    | A        |
| Rewrites  | `68d19f97-e3dc-4de6-8655-257aa70abe28` | FP    | D        |
| Rewrites  | `6d3e23e3-9c81-4773-a891-33561bd2a2f5` | FP    | A        |
| Rewrites  | `71964fa7-ddce-4a32-9dfd-de713cef65e4` | FP    | A        |
| Rewrites  | `73140c6c-faa9-448d-bf97-15b583feda2f` | FP    | C        |
| Rewrites  | `7b90354f-af26-473d-972b-9d788936e520` | FP    | B        |
| Rewrites  | `7de38575-1ad5-4ee1-ba69-324abebfb356` | FP    | D        |
| Rewrites  | `8919afd1-db7d-4c8b-b3ba-3e2c8266323f` | FP    | D        |
| Rewrites  | `8b2b39d1-bbe5-4ddd-86ed-27a0c6ef833d` | FP    | C        |
| Rewrites  | `8bd18feb-70f6-4cce-9a8b-7bd130a8edf2` | FP    | A        |
| Rewrites  | `951c8182-767c-404d-9cf2-f9e2dfac649e` | FP    | B        |
| Rewrites  | `973a99b9-a002-4e39-b44c-f1f5582935fc` | FP    | A        |
| Rewrites  | `9ff2d065-4aac-4fad-bec1-fef28b461e5a` | FP    | A        |
| Rewrites  | `a2a32194-c0b0-4166-ba6a-a1a88899c930` | FP    | A        |
| Rewrites  | `a3a1bf3b-0303-4182-be29-22bec454ab59` | FP    | A        |
| Rewrites  | `a80ba762-6286-470e-97e7-918051509caa` | FP    | A        |
| Rewrites  | `c22ef4a5-621b-4d1c-a6fc-ff08a23ed2a2` | FP    | B        |
| Rewrites  | `cca06278-76b2-421e-a6ac-15bcf0e7c40a` | FP    | A        |
| Rewrites  | `cd99f953-a8da-406b-a1fe-c5b081c25988` | FP    | A        |
| Rewrites  | `d4cd3e94-67fa-4d58-ad41-48d03a503480` | FP    | A        |
| Rewrites  | `e1132233-de35-498a-bf75-37143e007ac8` | FP    | B        |
| Rewrites  | `f2665b26-dcca-4dd2-b639-6483dcf3d894` | FP    | B        |
| Rewrites  | `f9481c2f-7518-4a29-96e6-f7420f3fa559` | FP    | D        |
| Rewrites  | `ff99f5f9-f313-40de-b210-8d76ebd36c7c` | FP    | B        |

### R16

| Dataset   | Requirement ID                         | Error | Category |
| --------- | -------------------------------------- | ----- | -------- |
| Originals | `71964fa7-ddce-4a32-9dfd-de713cef65e4` | FP    | A        |

### R10

| Dataset   | Requirement ID                         | Error | Category |
| --------- | -------------------------------------- | ----- | -------- |
| Originals | `7b90354f-af26-473d-972b-9d788936e520` | FN    | A        |
| Originals | `e4eabf6d-1fd1-4931-b010-3ce1f840504c` | FN    | A        |
| Originals | `1910de0a-054a-407d-b782-ae3ade769935` | FN    | A        |
| Originals | `a5399c8c-6f12-47ae-905c-f48711427dbb` | FN    | A        |
| Originals | `27fc318e-bef6-4fcc-8baf-bb8e3c824be2` | FN    | A        |
| Originals | `6d3e23e3-9c81-4773-a891-33561bd2a2f5` | FP    | B        |
| Rewrites  | `1ee3cc43-1df4-4055-80ac-902da691498f` | FP    | B        |
| Rewrites  | `27fc318e-bef6-4fcc-8baf-bb8e3c824be2` | FP    | B        |
| Rewrites  | `39f61d05-0b60-4770-b765-7c6dff722a72` | FP    | B        |
| Rewrites  | `3c26d659-da87-4a37-b2f9-94dc529632ca` | FP    | B        |
| Rewrites  | `6a0f4726-3266-4da0-8f6d-d60add0fb4dd` | FP    | B        |
| Rewrites  | `6d3e23e3-9c81-4773-a891-33561bd2a2f5` | FP    | B        |
| Rewrites  | `bee79059-bbfc-486c-b801-6807b5264cc1` | FP    | B        |
| Rewrites  | `e4eabf6d-1fd1-4931-b010-3ce1f840504c` | FN    | A        |

### R32

| Dataset   | Requirement ID                         | Error | Category |
| --------- | -------------------------------------- | ----- | -------- |
| Originals | `54125dc3-2e28-4f9f-bee6-97118e6271c2` | FN    | A        |
| Originals | `cca06278-76b2-421e-a6ac-15bcf0e7c40a` | FP    | B        |
| Originals | `6a12dc57-f406-410b-b5ba-a1226e449bc0` | FP    | C        |
| Originals | `50bdac20-536a-40be-94ea-3c421cf97bda` | FP    | C        |
| Originals | `a10ef9da-d244-4769-9b57-cf5624ef9f75` | FP    | B        |
| Rewrites  | `1ee3cc43-1df4-4055-80ac-902da691498f` | FP    | B        |
| Rewrites  | `3fe08bf9-c531-48ec-8897-41e5b79be2e6` | FP    | B        |
| Rewrites  | `50bdac20-536a-40be-94ea-3c421cf97bda` | FP    | C        |
| Rewrites  | `ec8b15c1-5ca6-4c3d-b039-5a377fbc2e46` | FP    | C        |

## 5. True-positive index for the higher-performing rules

The following 52 checks all have expected_violation=True and predicted_violation=True. Explanations are available in the linked predictions.csv files.

| Rule | Dataset   | Requirement ID                         |
| ---- | --------- | -------------------------------------- |
| R16  | Originals | `1f287860-3f01-487f-a2c7-10096664a147` |
| R16  | Originals | `e5069573-c237-468f-b452-f70083d39393` |
| R16  | Originals | `08c3a101-4c73-4a3d-b860-d196c363c88e` |
| R16  | Originals | `a5399c8c-6f12-47ae-905c-f48711427dbb` |
| R16  | Originals | `24ae9455-3891-436d-8ffa-98fc1806cba9` |
| R16  | Originals | `e1132233-de35-498a-bf75-37143e007ac8` |
| R16  | Originals | `f2665b26-dcca-4dd2-b639-6483dcf3d894` |
| R16  | Originals | `f7a30de6-d74b-4e1f-9765-2f4477524b0d` |
| R16  | Originals | `7de38575-1ad5-4ee1-ba69-324abebfb356` |
| R16  | Originals | `98f1da4e-22de-4c43-b2a4-735f61b8a4c7` |
| R16  | Rewrites  | `08c3a101-4c73-4a3d-b860-d196c363c88e` |
| R16  | Rewrites  | `1f287860-3f01-487f-a2c7-10096664a147` |
| R16  | Rewrites  | `24ae9455-3891-436d-8ffa-98fc1806cba9` |
| R16  | Rewrites  | `71964fa7-ddce-4a32-9dfd-de713cef65e4` |
| R16  | Rewrites  | `7de38575-1ad5-4ee1-ba69-324abebfb356` |
| R16  | Rewrites  | `98f1da4e-22de-4c43-b2a4-735f61b8a4c7` |
| R16  | Rewrites  | `a5399c8c-6f12-47ae-905c-f48711427dbb` |
| R16  | Rewrites  | `cd3e21de-1949-4536-a155-17c89b6ec6e9` |
| R16  | Rewrites  | `e1132233-de35-498a-bf75-37143e007ac8` |
| R16  | Rewrites  | `e5069573-c237-468f-b452-f70083d39393` |
| R16  | Rewrites  | `f2665b26-dcca-4dd2-b639-6483dcf3d894` |
| R10  | Originals | `5cdfa5c5-6abf-419f-acb8-468a12616792` |
| R10  | Originals | `8bd18feb-70f6-4cce-9a8b-7bd130a8edf2` |
| R10  | Originals | `333a1916-740b-447d-bd84-2e62ed8b067e` |
| R10  | Originals | `ffe148e6-4370-4da5-ac1d-50c029645398` |
| R10  | Originals | `ff99f5f9-f313-40de-b210-8d76ebd36c7c` |
| R10  | Originals | `68d19f97-e3dc-4de6-8655-257aa70abe28` |
| R10  | Originals | `cd3e21de-1949-4536-a155-17c89b6ec6e9` |
| R10  | Originals | `39f61d05-0b60-4770-b765-7c6dff722a72` |
| R10  | Originals | `973a99b9-a002-4e39-b44c-f1f5582935fc` |
| R10  | Originals | `6a0f4726-3266-4da0-8f6d-d60add0fb4dd` |
| R10  | Originals | `3c26d659-da87-4a37-b2f9-94dc529632ca` |
| R10  | Originals | `1ee3cc43-1df4-4055-80ac-902da691498f` |
| R10  | Rewrites  | `333a1916-740b-447d-bd84-2e62ed8b067e` |
| R10  | Rewrites  | `5cdfa5c5-6abf-419f-acb8-468a12616792` |
| R10  | Rewrites  | `68d19f97-e3dc-4de6-8655-257aa70abe28` |
| R10  | Rewrites  | `7b90354f-af26-473d-972b-9d788936e520` |
| R10  | Rewrites  | `8bd18feb-70f6-4cce-9a8b-7bd130a8edf2` |
| R10  | Rewrites  | `973a99b9-a002-4e39-b44c-f1f5582935fc` |
| R10  | Rewrites  | `ffe148e6-4370-4da5-ac1d-50c029645398` |
| R32  | Originals | `ccf3541e-cc42-4905-b8fd-0441131f15ff` |
| R32  | Originals | `c22ef4a5-621b-4d1c-a6fc-ff08a23ed2a2` |
| R32  | Originals | `3fe08bf9-c531-48ec-8897-41e5b79be2e6` |
| R32  | Originals | `5ca5b32c-3aef-4c4f-a7d0-4d9e7ba57c27` |
| R32  | Rewrites  | `5ca5b32c-3aef-4c4f-a7d0-4d9e7ba57c27` |
| R32  | Rewrites  | `7de38575-1ad5-4ee1-ba69-324abebfb356` |
| R32  | Rewrites  | `a10ef9da-d244-4769-9b57-cf5624ef9f75` |
| R32  | Rewrites  | `c22ef4a5-621b-4d1c-a6fc-ff08a23ed2a2` |
| R32  | Rewrites  | `cca06278-76b2-421e-a6ac-15bcf0e7c40a` |
| R32  | Rewrites  | `ccf3541e-cc42-4905-b8fd-0441131f15ff` |
| R32  | Rewrites  | `cd99f953-a8da-406b-a1fe-c5b081c25988` |
| R32  | Rewrites  | `f9481c2f-7518-4a29-96e6-f7420f3fa559` |

## 6. Summary

In these zero-shot results, rules with direct linguistic cues tended to achieve higher F1-scores, whereas rules involving applicability, system-level subject selection, and quantitative acceptance criteria more frequently disagreed with the annotations. The relationship is descriptive: rule coverage, support, paired data and annotation ambiguity limit generalization.
