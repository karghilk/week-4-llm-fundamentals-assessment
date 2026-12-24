### Findings from the recorded run

**Routing.** Basic, structured and few-shot prompts matched both fields on 0, 4 and 6 of 15 tickets respectively. The best prompt recognised 11 categories but only 8 priorities. It labelled a blurry logo Technical/Medium instead of Technical/Low. Keep manual triage until a larger, independently labelled test set demonstrates acceptable performance.

**Extraction.** Both modes produced five valid, exact answers. These short, explicit resumes leave little room to measure an advantage. Test missing dates, overlapping jobs and multiple names before relying on the extractor.

**Arithmetic.** Hand review of numerical answers gives 2/5 direct versus 3/5 with the added instruction. Requiring the requested final marker reduces these to 1/5 and 2/5. The direct distance answer and the step-prompt bag answer were numerically correct without the marker. One small paired run cannot establish a general improvement.

Problem | Calculation | Direct answer | Step prompt answer
---|---|---:|---:
Cups | 6 × 8 − 13 = 35 | 35 | 1
Bill | (720 − 120) ÷ 3 = 200 | 240 | 240
Train | 60 × 2.5 + 35 = 185 | 185 | 185
Bag | 900 × 0.8 + 30 = 750 | 876 | 750
Tank | 80 × 0.75 + 12 = 72 | 22 | 72

**Sampling.** Greedy decoding gave two distinct replies, with the same wording repeated four times. Do not assume perfect reproducibility. Both higher temperatures gave five unique replies, though 1.2 drifted into donation slogans. At temperature 0.7, top-p 0.3 repeated the same opening in all five replies. At 0.95 the sentence structures varied more. For creative drafts try 0.7 and 0.95 with review.

**Rewrites.** Naming the labels turned generic advice into a usable Billing prediction. Specifying the resume keys recovered all fields, but the model wrapped an array in Markdown. A clearer object instruction plus JSON mode produced the required object. The delivery rewrite requested an ID but initially produced instructions for an agent. Adding a role and an example yielded a direct apology and ID request, though it still exceeded the one-sentence limit. These follow-ups changed multiple factors, so they cannot isolate the effect of one change.
