# Week 4 • LLM fundamentals

Open **Report.html** locally for the measured results. The 102 main Qwen calls are recorded in results/lab.json and results/toolkit.json. Two additional rewrite trials are in results/refinements.json. Each record includes raw text, the prompt, generation settings, token counts and a stop reason. Gold labels are in golden.py. No API key is needed.

## Windows demonstration

1. Extract the ZIP. Open PowerShell in the folder containing Run.ps1. Install 64-bit Python 3.12 with the Python launcher if needed.
2. Run the following command. This sets the execution policy only for the new process.

~~~powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\Run.ps1
~~~

First run needs internet and several GB of free space for CPU packages and model caches. Model weights are excluded. The launcher creates .venv then runs tests and each task. Later use `.\.venv\Scripts\python.exe run.py`. Each fresh run goes under runs with a timestamp and leaves the supplied evidence intact. Re-run report.py inside a completed run after adding your own results/review.json, following the example format. Pending ratings prevent stale reviews carrying over. Review the synthetic labels and explain your own decisions before submitting.

## Demo order

- Task 1 uses o200k_base. Inspect results/texts.json and tokens.md. Change the two per-million prices if needed.
- Task 2 uses Qwen2.5-0.5B-Instruct Q4_K_M, ChatML, no web access. Compare Fiction and Caution, then check the reference calculations in safeguards.md. Generated Python is displayed as text only.
- Task 3 uses NumPy with seed 42. Show results/attention.txt and positions.png, then the two CPU pipelines in hf_demo.py. GPT-2 stops after 20 new tokens and may end mid-sentence.
- Task 4 reads prompts/v1.txt through v3.txt and golden.py. Check outputs against the expected values, including the failed cases. The structured prompt is zero-shot. The third adds three separate examples. The sampling experiment reuses one condition for both comparisons.
- report.py combines the outputs into a self-contained offline report. The standalone task scripts write directly into their current results folder. Use run.py for fresh runs.

## Reproduction notes

Original execution used Linux CPU, Python 3.12, llama-cpp-python 0.3.16 built locally, torch 2.8.0+cpu, transformers 4.57.3, Pydantic 2.13.4 and tiktoken 0.14.0. Windows requirements select llama-cpp-python 0.3.18 for its prebuilt CPU wheel. Platform, model revision and backend changes can affect outputs. Qwen SHA-256 was 74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db.

Optional QWEN_PATH points to an existing matching GGUF file. BERT_PATH and GPT_PATH can point to local Hugging Face model directories. Otherwise the scripts use the public repositories below.

- [Qwen GGUF](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF)
- [BERT](https://huggingface.co/google-bert/bert-base-uncased)
- [GPT-2](https://huggingface.co/openai-community/gpt2)

The ZIP includes a Git bundle for optional history inspection. From the extracted project run `git clone history.bundle ../Week4-history` to restore the local commits. No remote was configured. Keep private files out of Git.
