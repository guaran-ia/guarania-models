# Gemma3 4B (Full CPT)

| Variant | Guarani Average | Guarani Gain | English Average | English Gain | Spanish Average | Spanish Gain |
| --- | --- | --- | --- | --- | --- | --- |
| base | 25.60 | -- | **61.83 (60.35, 63.30)** | **--** | 59.39 (57.98, 60.80) | -- |
| C1 (Full CPT) | 35.01 | +9.41 | 61.77 (60.32, 63.22) | -0.06 | **59.51 (57.99, 61.02)** | **+0.12** |
| C2 (Full CPT) | 35.11 | +9.50 | 60.10 (58.68, 61.53) | -1.72 | 59.46 (57.95, 60.97) | +0.07 |
| C7 (Full CPT) | **35.52** | **+9.92** | 60.47 (59.01, 61.92) | -1.36 | 58.58 (57.07, 60.09) | -0.81 |

>[!Note]
> Values in parentheses are the lower and upper bounds of an approximate 95% confidence interval around the average score, computed as the average ± 1.96 times its propagated standard error. Average standard errors assume independent benchmark estimates. An interval is omitted when any included benchmark lacks a finite standard error in the evaluation output. FLORES+ chrF++ directions contribute to both their source and target language averages; FLORES+ BLEU is excluded.

## Variant reference
* C1: Kuatia (43,677,319 tokens)
* C2: Kuatia without synthetic (27,994,685 tokens)
* C3: Kuatia + 20% Spanish FineWeb-Edu (52,415,631 tokens)
* C4: Kuatia without synthetic + 20% Spanish FineWeb-Edu (36,732,997 tokens)
* C5: Kuatia + 20% FineWeb-Edu (52,412,827 tokens)
* C6: Kuatia without synthetic + 20% FineWeb-Edu (36,730,193 tokens)
* C7: Kuatia + 10% Spanish FineWeb-Edu + 10% FineWeb-Edu (52,415,521 tokens)
* C8: Kuatia without synthetic + 10% Spanish FineWeb-Edu + 10% FineWeb-Edu (36,732,887 tokens)

>[!Note]
> Token totals are the number of tokens in each configuration’s training split, as recorded in its data manifest.
