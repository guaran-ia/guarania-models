# Gemma3 4B (Full CPT)

| Perplexity metric | base | C1 (Full CPT) | C2 (Full CPT) | C7 (Full CPT) |
| --- | --- | --- | --- | --- |
| word perplexity | 6273.23 | 555.70 | 619.83 | **552.90** |
| byte perplexity | 2.88 | 2.15 | 2.18 | **2.15** |
| bits per byte | 1.53 | 1.10 | 1.12 | **1.10** |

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
