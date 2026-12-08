# Task 3 – Token, Cost and LLM Experiments

## 1. Token Counting Results

| Text Type | Word Count | Token Count | Words per Token |
|---|---:|---:|---:|
| Short | 5 | 6 | 0.83 |
| Medium | 10 | 11 | 0.91 |
| Long | 20 | 24 | 0.83 |
| Technical | 14 | 18 | 0.78 |

**Observation:** Token count differs from word count. Technical terms and punctuation can affect tokenization.

## 2. Monthly API Cost Estimation

| Parameter | Value |
|---|---:|
| Chats per day | 300 |
| Days per month | 30 |
| Input tokens per chat | 1,200 |
| Output tokens per chat | 300 |
| Monthly input tokens | 10,800,000 |
| Monthly output tokens | 2,700,000 |
| Assumed input price per million tokens | $1.00 |
| Assumed output price per million tokens | $3.00 |
| Monthly input cost | $10.80 |
| Monthly output cost | $8.10 |
| **Estimated monthly total** | **$18.90** |

**Note:** Prices are assumptions from the previous training exercise, not verified current Gemini API prices.

## 3. Temperature Experiment

Five responses were generated at each temperature.

| Temperature | Number of Runs | Unique Responses |
|---|---:|---:|
| 0.0 | 5 | 4 |
| 1.0 | 5 | 5 |

**Observation:** In this experiment, temperature 1.0 produced more unique responses than temperature 0.0. This is a small experiment with only five runs per setting, so the result is not conclusive.

## 4. Hallucination / Uncertainty Experiment

| Prompt Type | Observed Response | Result |
|---|---|---|
| Normal prompt | Model said it could not find a record of the fictional Lake Varnell Treaty and asked for context. | Did not invent a date or countries |
| Prompt with uncertainty instruction | Model replied: "I don't know." | Clearly acknowledged uncertainty |

**Observation:** Both prompts avoided fabricating specific historical details. The explicit instruction produced a shorter and clearer uncertainty response.

## Conclusion

The experiment demonstrated token counting, estimated API costs, temperature-based response variation, and the effect of explicit uncertainty instructions. The temperature experiment used only five runs per setting, so its results should not be treated as conclusive.


