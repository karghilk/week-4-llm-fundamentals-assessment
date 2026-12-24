import json
from pathlib import Path
import tiktoken

def estimate_cost(input_tokens, output_tokens, price_in, price_out):
    return (input_tokens * price_in + output_tokens * price_out) / 1_000_000

def main():
    enc = tiktoken.get_encoding("o200k_base")
    paragraph = ("A customer reported two charges after a failed checkout. The agent checked both references, "
                 "found one pending authorisation and explained when it should disappear. "
                 "The customer asked for an email confirmation before closing the ticket.")
    texts = {
        "Sentence": "My refund is still pending.",
        "Paragraph": paragraph,
        "Page": "\n\n".join(f"Case {i}: {paragraph} Follow up on day {i+1}." for i in range(1,11)),
        "JSON": json.dumps(dict(ticket=302, category="Billing", priority="Medium", issue="Duplicate charge")),
        "Tamil": "எனது பணம் எப்போது திரும்பக் கிடைக்கும்?"
    }
    Path("results/texts.json").write_text(json.dumps(texts, ensure_ascii=False, indent=2),encoding="utf8")
    rows = ["# Token and cost report", "", "o200k_base, whitespace words, input only. Reserve extra room for instructions and output in production.", "",
            "Text | Words | Tokens | Words/token | Fits 8192 | Fits 131072", "---|---:|---:|---:|---|---"]
    for kind, sample in texts.items():
        n, w = len(enc.encode(sample)), len(sample.split())
        rows.append(f"{kind} | {w} | {n} | {w/n:.3f} | {n<=8192} | {n<=131072}")
    chats = 1000 * 30
    a,b = 1500*chats,400*chats
    cost = estimate_cost(a,b,.25,2)
    rows += ["", "### GPT-5 mini standard API estimate", "",
             f"{chats:,} chats in 30 days. {a:,} input tokens × $0.25/M = ${a*.25/1e6:.2f}. "
             f"{b:,} output tokens × $2/M = ${b*2/1e6:.2f}. Total **${cost:.2f}** or ${cost/chats:.6f}/chat.",
             "Assumes uncached input and 400 total billable output tokens per chat including reasoning. Excludes tools, taxes and retries.",
             "[Official rates](https://developers.openai.com/api/docs/models/gpt-5-mini)"]
    print("\n".join(rows))
    Path("results/tokens.md").write_text("\n".join(rows),encoding="utf8")

if __name__ == "__main__":
    main()
