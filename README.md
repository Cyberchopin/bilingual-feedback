<div align="center">

# Bilingual Feedback Analyzer

### Turn English and Chinese reviews into a follow-up list.

**Python · Ollama** &nbsp; · &nbsp; 12 reviews · 5 follow-ups

[Demo](#demo) &nbsp; / &nbsp; [Architecture](#architecture) &nbsp; / &nbsp; [Run locally](#run-locally) &nbsp; / &nbsp; [Limits](#limits)

</div>

![12 reviews · 5 follow-ups from synthetic sample data](overview.svg)

## Demo

A support lead can see which topics attract complaints, then trace each suggested action back to the original line. The figure uses the offline keyword baseline.

| Customer message | Topic | Sentiment | Suggested next step |
|---|---|---|---|
| 物流很快 | Delivery | Positive | None |
| 退款太慢 | Billing | Negative | Check payment history |
| Great product but slow delivery | Delivery | Mixed | Check tracking |
| Product arrived broken | Product | Negative | Inspect reported defect |

[Inspect the complete JSON report](example.json) including the 12 source messages, topic matrix and 5 flagged lines.

## Architecture

```mermaid
flowchart TD
 A[One review per line] --> B{Mode}
 B -->|Offline| C[Bilingual keywords]
 B -->|Local AI| D[Ollama JSON response]
 D --> E{Allowed labels?}
 E -->|No| F[Manual review]
 E -->|Yes| G[Topic and sentiment]
 C --> G
 G --> H[Matrix and follow-up list]
 F --> H
```

## Run locally

```bash
python analyze.py sample.txt
python verify.py
# Optional local Ollama with an installed model
python analyze.py sample.txt qwen2.5:3b
```

[analyze.py](analyze.py) reads UTF-8 lines from [sample.txt](sample.txt) or your text file. Redirect stdout to a JSON file to save the report. [verify.py](verify.py) checks the sample totals, follow-up lines, empty input and an invalid mocked model reply.

## Limits

No live Ollama inference was used for this demo. The baseline assigns one topic per line and can miss sarcasm, negation or overlapping topics. For example, “not great” still matches “great”. Follow-ups are suggestions only.
