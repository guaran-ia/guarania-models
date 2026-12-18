# Evaluation Information Sheet

## Model variants

| Model | Variant | Training Method | Training Data | LoRA Rank |
| --- | --- | --- | --- | --- |
| Gemma3 12B | Gemma3 12B Base | Base |  |  |
| Gemma3 12B | Gemma3 12B | LoRA | Kuatia + 10% Spanish FineWeb-Edu + 10% FineWeb-Edu | 256 |
| Gemma3 4B | Gemma3 4B Base | Base |  |  |
| Gemma3 4B | Gemma3 4B | LoRA | Kuatia + 10% Spanish FineWeb-Edu + 10% FineWeb-Edu | 256 |
| Gemma4 12B | Gemma4 12B Base | Base |  |  |
| Gemma4 12B | Gemma4 12B | LoRA | Kuatia + 10% Spanish FineWeb-Edu + 10% FineWeb-Edu | 256 |
| Gemma4 2B | Gemma4 2B Base | Base |  |  |
| Gemma4 2B | Gemma4 2B | LoRA | Kuatia + 10% Spanish FineWeb-Edu + 10% FineWeb-Edu | 256 |
| Gemma4 4B | Gemma4 4B Base | Base |  |  |
| Gemma4 4B | Gemma4 4B | LoRA | Kuatia + 10% Spanish FineWeb-Edu + 10% FineWeb-Edu | 256 |

> **Shared CPT setup:** Trained variants use LoRA r256 with dataset configuration C7: Kuatia + 10% Spanish FineWeb-Edu + 10% FineWeb-Edu.

## Benchmarks

| Benchmark | Language | Metric | Instances | Shots | Score Split |
| --- | --- | --- | --- | --- | --- |
| Belebele | Guarani (GN) | acc | 900 | 1 | test |
| Belebele | Spanish (ES) | acc | 900 | 1 | test |
| Belebele | English (EN) | acc | 900 | 1 | test |
| CoreGuapa Perplexity | Guarani (GN) | word_perplexity, byte_perplexity, bits_per_byte | 66 | 0 | test |
| FLORES+ translation (English → Guarani) | English → Guarani | bleu, chrF++ | 997 | 1 | dev |
| FLORES+ translation (Guarani → English) | Guarani → English | bleu, chrF++ | 997 | 1 | dev |
| FLORES+ translation (Guarani → Spanish) | Guarani → Spanish | bleu, chrF++ | 997 | 1 | dev |
| FLORES+ translation (Spanish → Guarani) | Spanish → Guarani | bleu, chrF++ | 997 | 1 | dev |
| Global MMLU Lite | Guarani (GN) | acc | 400 | 5 | test |
| Global MMLU Lite | Spanish (ES) | acc | 400 | 5 | test |
| Global MMLU Lite | English (EN) | acc | 400 | 5 | test |
| Include 2 0 | Guarani (GN) | em_hard, em_soft | 2,845 | 0 | test |
| Include 2 0 | Spanish (ES) | em_hard, em_soft | 214 | 0 | test |
| MGSM | Guarani (GN) | exact_match | 250 | 5 | test |
| MultiWikiQA | Guarani (GN) | exact_match, f1 | 5,003 | 2 | train |
| MultiWikiQA | Spanish (ES) | exact_match, f1 | 5,001 | 2 | train |
| MultiWikiQA | English (EN) | exact_match, f1 | 4,999 | 2 | train |
| PIQA | Guarani (GN) | acc_norm | 100 | 0 | test |
| TruthfulQA MC1 | Spanish (ES) | acc | 789 | 6 | val |
| TruthfulQA MC1 | English (EN) | acc | 817 | 6 | validation |
| WNLI | Guarani (GN) | acc | 49 | 5 | dev |

>[!Note]
> Instances are the effective examples evaluated by LM-Eval; shots are the configured few-shot examples. Score split is the dataset split used to calculate the benchmark metrics.
