# Gemma4 4B (LoRA)

| Variant | Guarani Average | Guarani Gain | English Average (-95% CI, +95% CI) | English Gain | Spanish Average (-95% CI, +95% CI) | Spanish Gain |
| --- | --- | --- | --- | --- | --- | --- |
| base | 31.66 | -- | **65.35 (63.93, 66.77)** | **--** | **65.65 (64.19, 67.12)** | **--** |
| C7 (LoRA r128) | 37.38 | +5.73 | 64.09 (62.63, 65.55) | -1.26 | 64.22 (62.74, 65.71) | -1.43 |
| C7 (LoRA r256) | **38.67** | **+7.01** | 64.10 (62.61, 65.59) | -1.25 | 63.90 (62.43, 65.37) | -1.76 |
| C7 (LoRA r512) | 38.31 | +6.65 | 62.25 (60.79, 63.72) | -3.09 | 62.43 (60.93, 63.92) | -3.23 |
| C7 (LoRA r64) | 36.85 | +5.19 | 63.15 (61.76, 64.55) | -2.19 | 63.29 (61.81, 64.77) | -2.37 |

>[!Note]
> 95% confidence intervals are approximate normal intervals computed as the average score ± 1.96 times its propagated standard error. Average standard errors assume independent benchmark estimates. An interval is omitted when any included benchmark lacks a finite standard error in the evaluation output. FLORES+ chrF++ directions contribute to both their source and target language averages; FLORES+ BLEU is excluded.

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
