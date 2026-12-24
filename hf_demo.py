import os,json
from pathlib import Path
import torch
from transformers import pipeline

torch.set_num_threads(4)
mask = pipeline("fill-mask",model=os.getenv("BERT_PATH","google-bert/bert-base-uncased"),device=-1)
sentence = "The capital of France is [MASK]."
best = mask(sentence,top_k=1)[0]
del mask
generate = pipeline("text-generation",model=os.getenv("GPT_PATH","openai-community/gpt2"),device=-1)
prefix = "The customer called because"
out = generate(prefix,do_sample=False,max_new_tokens=20,pad_token_id=generate.tokenizer.eos_token_id)[0]
report = dict(mask=sentence,bert=best,prefix=prefix,gpt2=out)
print(report)
Path("results/huggingface.json").write_text(json.dumps(report,indent=2),encoding="utf8")
