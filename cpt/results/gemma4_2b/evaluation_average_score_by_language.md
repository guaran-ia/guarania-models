# Gemma4 2B (Full CPT)

| Variant | Guarani Average | Guarani Gain | English Average | English Gain | Spanish Average | Spanish Gain |
| --- | --- | --- | --- | --- | --- | --- |
| base | 26.45 | -- | **58.65 (57.13, 60.17)** | **--** | **57.96 (56.42, 59.49)** | **--** |
| C7 (Full CPT) | **33.54** | **+7.08** | 58.32 (56.80, 59.83) | -0.33 | 56.92 (55.39, 58.45) | -1.03 |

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
