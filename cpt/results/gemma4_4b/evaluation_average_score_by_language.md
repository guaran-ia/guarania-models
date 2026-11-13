# Gemma4 4B (Full CPT, LoRA)

| Variant | Guarani Average | Guarani Gain | English Average (-95% CI, +95% CI) | English Gain | Spanish Average (-95% CI, +95% CI) | Spanish Gain |
| --- | --- | --- | --- | --- | --- | --- |
| base | 31.66 | -- | **65.35 (63.93, 66.77)** | **--** | **65.65 (64.19, 67.12)** | **--** |
| C1 (Full CPT) | 36.19 | +4.53 | 62.23 (60.78, 63.68) | -3.11 | 62.14 (60.62, 63.66) | -3.52 |
| C2 (Full CPT) | 35.09 | +3.43 | 60.99 (59.54, 62.44) | -4.36 | 62.33 (60.83, 63.84) | -3.32 |
| C3 (Full CPT) | 35.58 | +3.93 | 61.47 (60.05, 62.89) | -3.87 | 62.17 (60.66, 63.69) | -3.48 |
| C4 (Full CPT) | 35.55 | +3.89 | 61.07 (59.64, 62.49) | -4.28 | 61.86 (60.36, 63.36) | -3.80 |
| C5 (Full CPT) | 36.07 | +4.41 | 63.15 (61.68, 64.63) | -2.19 | 61.76 (60.25, 63.27) | -3.89 |
| C6 (Full CPT) | 34.78 | +3.13 | 62.35 (60.90, 63.79) | -3.00 | 61.69 (60.18, 63.19) | -3.97 |
| C7 (Full CPT) | 37.42 | +5.76 | 62.74 (61.27, 64.20) | -2.61 | 62.17 (60.68, 63.65) | -3.49 |
| C8 (Full CPT) | 37.81 | +6.15 | 62.26 (60.81, 63.70) | -3.09 | 62.82 (61.32, 64.32) | -2.83 |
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
