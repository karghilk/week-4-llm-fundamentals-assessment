### Findings from the Windows run

**Ticket routing.** The basic prompt got both fields right once in 15 trials. Explicit rules raised that to 2, and three examples raised it to 5. The few-shot version recognised 11 categories but only 7 priorities. It assigned Low to a payment failure that stopped all sales. Keep a human reviewer for urgent cases and check for full outages before routing.

**Resume extraction.** Both formats returned all five records correctly. The five short resumes contained explicit experience values. Test missing dates, overlapping roles and ambiguous skills before deciding whether JSON mode improves reliability. Keep Pydantic checks for either mode.

**Word problems.** Both prompts passed 1 of 5 strict checks. Only the cups problem passed directly and only the train problem passed with the extra instruction. The direct train response in the console gives 185 km but omits the required final marker. The strict score combines numerical accuracy and formatting. Some console responses were truncated, so a separate overall numerical score cannot be verified here.

**Sampling.** At top-p 0.95, temperature 0 repeated one slogan five times. Temperatures 0.7 and 1.2 each produced five different slogans. One response at 1.2 included an unrelated 404 error. At temperature 0.7, reducing top-p from 0.95 to 0.3 reduced unique replies from five to four and every reply started with the same two words. For draft slogans, start at 0.7 and 0.95 and review for relevance.

**Prompt repairs.** A fixed label list changed generic card advice into the correct Billing label. Naming the resume fields recovered the values but left a fenced array. The follow-up with JSON mode and a single-object instruction produced the required object. A support role and example changed delivery instructions into a direct apology and order ID request. The reply still used two sentences and exceeded the word limit.

**Recommendation.** Pilot extraction with validation and human review. Keep refund calculations in tested code. The model recovered the hidden code, but the caution prompt did not stop it inventing a research finding. Verify factual answers against approved sources.