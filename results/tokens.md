# Token and cost report

o200k_base, whitespace words, input only. Reserve extra room for instructions and output in production.

Text | Words | Tokens | Words/token | Fits 8192 | Fits 131072
---|---:|---:|---:|---|---
Sentence | 5 | 6 | 0.833 | True | True
Paragraph | 35 | 40 | 0.875 | True | True
Page | 420 | 510 | 0.824 | True | True
JSON | 9 | 25 | 0.360 | True | True
Tamil | 5 | 13 | 0.385 | True | True

### GPT-5 mini standard API estimate

30,000 chats in 30 days. 45,000,000 input tokens × $0.25/M = $11.25. 12,000,000 output tokens × $2/M = $24.00. Total **$35.25** or $0.001175/chat.
Assumes uncached input and 400 total billable output tokens per chat including reasoning. Excludes tools, taxes and retries.
[Official rates](https://developers.openai.com/api/docs/models/gpt-5-mini)