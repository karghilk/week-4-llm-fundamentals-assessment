import os, json
from pathlib import Path
from llama_cpp import Llama
from huggingface_hub import hf_hub_download

def load():
    path = os.getenv("QWEN_PATH") or hf_hub_download("Qwen/Qwen2.5-0.5B-Instruct-GGUF","qwen2.5-0.5b-instruct-q4_k_m.gguf")
    return Llama(model_path=path, n_ctx=4096, n_threads=1, n_threads_batch=1, use_mmap=False, verbose=False, chat_format="chatml")

def ask(model, prompt, system="Answer concisely.", temp=0, p=.95, seed=42, limit=96, mode=False):
    options = {"response_format":{"type":"json_object"}} if mode else {}
    res = model.create_chat_completion(messages=[dict(role="system",content=system),dict(role="user",content=prompt)],
        temperature=temp, top_p=p, top_k=0, repeat_penalty=1.0, seed=seed,max_tokens=limit,**options)
    choice=res["choices"][0]
    return dict(prompt=prompt,system=system,result=choice["message"]["content"].strip(),usage=res["usage"],
                finish=choice["finish_reason"],temperature=temp,top_p=p,seed=seed,json_mode=mode)

def save(name,data):
    Path("results/"+name+".json").write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding="utf8")
