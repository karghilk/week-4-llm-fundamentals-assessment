"""Keep original results intact by running a clean copy in a timestamped directory."""
from pathlib import Path
import datetime,shutil,sys,subprocess
root=Path(__file__).resolve().parent
dest=root/"runs"/datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
dest.mkdir(parents=True)
(dest/"results").mkdir()
for pattern in ("*.py","models.md","concepts.md","safeguards.md"):
    for path in root.glob(pattern):
        shutil.copy(path,dest)
shutil.copytree(root/"prompts",dest/"prompts")
print("Run folder",dest,flush=True)
for args in (["-m","unittest","-v"],["task1.py"],["task3.py"],["hf_demo.py"],["task2.py"],["task4.py"],["refine.py"],["report.py"]):
    print("Running",args,flush=True)
    subprocess.run([sys.executable,*args],cwd=dest,check=True)
print("Review new answers and rate them in",dest/"Report.html")
