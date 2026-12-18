# Gemma3 12B, Gemma3 4B, Gemma4 12B, Gemma4 2B, Gemma4 4B (LoRA)

| Perplexity metric | Gemma3 12B Base | Gemma3 12B | Gemma3 4B Base | Gemma3 4B | Gemma4 12B Base | Gemma4 12B | Gemma4 2B Base | Gemma4 2B | Gemma4 4B Base | Gemma4 4B |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| word perplexity | 2371.83 | 315.00 | 6273.23 | 463.63 | 1333.30 | **253.48** | 4461.14 | 610.67 | 1785.02 | 386.44 |
| byte perplexity | 2.56 | 2.01 | 2.88 | 2.10 | 2.39 | **1.95** | 2.77 | 2.17 | 2.48 | 2.06 |
| bits per byte | 1.36 | 1.00 | 1.53 | 1.07 | 1.26 | **0.97** | 1.47 | 1.12 | 1.31 | 1.04 |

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
