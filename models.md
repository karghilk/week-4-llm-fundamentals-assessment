# Model selection • 24 December 2026

A foundation model is pretrained broadly and can be adapted to many downstream tasks. Each row describes a specific checkpoint or service. Limits and access can differ within a family. Closed means the provider offers hosted inference without downloadable weights for that model.

Family and official source | Owner | Weights | Published token limit | Useful strengths
---|---|---|---|---
[GPT-5 mini](https://developers.openai.com/api/docs/models/gpt-5-mini) | OpenAI | Closed | 400,000 context | Well-defined tasks, structured output and tool calls
[Claude Haiku 4.5](https://platform.claude.com/docs/en/models/haiku-4-5/overview) | Anthropic | Closed | 200,000 context | Fast text and image processing, coding
[Llama 3.2 3B Instruct](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct) | Meta | Downloadable under Llama 3.2 Community License | 128K context | Compact local summarisation, rewriting and retrieval assistants
[Gemini 2.5 Flash](https://ai.google.dev/gemini-api/docs/models/gemini-2.5-flash) | Google DeepMind | Closed | 1,048,576 input | Long multimodal inputs, document and video analysis

Google reports an input limit. Allow for output and system instructions according to each API. The cost exercise uses GPT-5 mini only. No comparative model benchmark was run here.

### Public support bot • GPT-5 mini

1. Use the hosted API for constrained FAQ answers and routing.
2. Structured outputs make categories easy to validate.
3. The specified workload costs an estimated $35.25 per 30 days for tokens.
4. Retrieve current policy passages and remove unnecessary identifiers.
5. Pilot on real ticket types and escalate disputed refunds to staff.

### Private on-premise tool • Llama 3.2 3B Instruct

1. Download the weights under Meta’s licence and serve them internally.
2. The compact model is a practical starting point for limited hardware.
3. Use it to summarise internal notes with access-controlled retrieval.
4. Disable external telemetry and restrict access to prompts and logs.
5. Benchmark memory, speed and factual errors before approving deployment.
