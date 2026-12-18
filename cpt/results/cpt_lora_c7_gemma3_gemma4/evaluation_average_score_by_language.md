# Gemma3 12B, Gemma3 4B, Gemma4 12B, Gemma4 2B, Gemma4 4B (LoRA)

| Variant | Guarani Average | Guarani Gain | English Average | English Gain | Spanish Average | Spanish Gain |
| --- | --- | --- | --- | --- | --- | --- |
| Gemma3 12B Base | 33.25 | -- | **71.16 (69.78, 72.54)** | -- | **70.17 (68.49, 71.86)** | -- |
| Gemma3 12B | 45.98 | +12.73 | 70.09 (68.68, 71.50) | -1.07 | 68.51 (66.76, 70.25) | -1.67 |
| Gemma3 4B Base | 23.39 | -- | 61.89 (60.35, 63.43) | -- | 60.71 (58.86, 62.56) | -- |
| Gemma3 4B | 38.46 | **+15.08** | 58.89 (57.30, 60.48) | -3.00 | 58.88 (57.02, 60.74) | -1.83 |
| Gemma4 12B Base | 39.23 | -- | 69.84 (68.45, 71.22) | -- | 60.70 (59.05, 62.35) | -- |
| Gemma4 12B | **47.44** | +8.21 | 70.39 (68.99, 71.78) | **+0.55** | 69.62 (67.93, 71.31) | **+8.92** |
| Gemma4 2B Base | 26.47 | -- | 59.14 (57.55, 60.73) | -- | 57.67 (55.79, 59.56) | -- |
| Gemma4 2B | 34.67 | +8.20 | 57.56 (55.95, 59.16) | -1.58 | 53.82 (51.92, 55.72) | -3.85 |
| Gemma4 4B Base | 35.38 | -- | 68.49 (67.05, 69.92) | -- | 66.28 (64.51, 68.04) | -- |
| Gemma4 4B | 42.39 | +7.01 | 64.41 (62.89, 65.92) | -4.08 | 64.88 (63.14, 66.63) | -1.39 |

>[!Note]
> Values in parentheses are the lower and upper bounds of an approximate 95% confidence interval around the average score, computed as the average ± 1.96 times its propagated standard error. Average standard errors assume independent benchmark estimates. An interval is omitted when any included benchmark lacks a finite standard error in the evaluation output. FLORES+ chrF++ directions contribute to both their source and target language averages; FLORES+ BLEU is excluded.

> **Shared CPT setup:** Trained variants use LoRA r256 with dataset configuration C7: Kuatia + 10% Spanish FineWeb-Edu + 10% FineWeb-Edu.

## Variant reference
* C1: Kuatia (70,583,334 tokens)
* C2: Kuatia without synthetic (67,272,873 tokens)
* C3: Kuatia + 20% Spanish FineWeb-Edu (84,700,653 tokens)
* C4: Kuatia without synthetic + 20% Spanish FineWeb-Edu (81,390,192 tokens)
* C5: Kuatia + 20% FineWeb-Edu (84,700,053 tokens)
* C6: Kuatia without synthetic + 20% FineWeb-Edu (81,389,592 tokens)
* C7: Kuatia + 10% Spanish FineWeb-Edu + 10% FineWeb-Edu (84,700,948 tokens)
* C8: Kuatia without synthetic + 10% Spanish FineWeb-Edu + 10% FineWeb-Edu (81,390,487 tokens)

>[!Note]
> Token totals are the number of tokens in each configuration’s training split, as recorded in its data manifest.
