# Bilingual Feedback

Portfolio demo with synthetic inputs.

Run python analyze.py sample.txt for a keyword baseline. For local AI, start Ollama with an installed bilingual model and run python analyze.py sample.txt qwen2.5:3b. One message per line. JSON output includes sentiment totals and topics. Errors go to review. Rules miss sarcasm and complex negation. Example output uses rules only.
