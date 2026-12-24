import json,re
from pathlib import Path
from pydantic import BaseModel,ConfigDict,Field,ValidationError
from engine import ask,load,save
from golden import tickets,resumes,problems

class Resume(BaseModel):
    model_config=ConfigDict(strict=True,extra="forbid")
    name:str=Field(min_length=1)
    skills:list[str]
    years_experience:int=Field(ge=0)

def validate(raw):
    try:
        json.loads(raw)
    except ValueError:
        return "invalid JSON",None
    try:
        return "valid",Resume.model_validate_json(raw).model_dump()
    except ValidationError:
        return "invalid schema",None

def run():
    model=load()
    rows=[]
    def record(group,variant,response,**fields):
        rows.append(dict(group=group,variant=variant,**response,**fields))
        save("toolkit",rows)
        print(len(rows),group,variant,response["result"][:60],flush=True)

    for version in ("v1","v2","v3"):
        system=Path(f"prompts/{version}.txt").read_text(encoding="utf8")
        for ticket,cat,priority in tickets:
            answer=ask(model,ticket,system,limit=24)
            parts=[x.strip().lower() for x in answer["result"].split("|")]
            expected=cat+"|"+priority
            record("ticket",version,answer,expected=expected,
                   category_ok=parts[0]==cat.lower(),priority_ok=len(parts)==2 and parts[1]==priority.lower(),
                   correct=parts==expected.lower().split("|"))

    for mode in (False,True):
        for paragraph,name,skills,years in resumes:
            system='Extract one JSON object only. Use keys name (string), skills (array of strings in order mentioned), years_experience (integer).'
            answer=ask(model,paragraph,system,mode=mode)
            status,obj=validate(answer["result"])
            expected=Resume(name=name,skills=skills,years_experience=years).model_dump()
            record("resume","JSON" if mode else "plain",answer,status=status,expected=expected,correct=obj==expected)

    for step in (False,True):
        for question,expected in problems:
            prompt=question+(" Think step by step." if step else "")+" End with Final: followed by the number."
            answer=ask(model,prompt,limit=160)
            found=re.findall(r"Final:\s*([0-9]+(?:\.[0-9]+)?)",answer["result"],re.I)
            record("math","step" if step else "direct",answer,expected=expected,
                   correct=bool(found) and float(found[-1])==expected)

    for t,p in [(0,.95),(.7,.95),(1.2,.95),(.7,.3)]:
        for seed in range(31,36):
            answer=ask(model,"Write one playful slogan of at most ten words for a robot that sorts support tickets.",temp=t,p=p,seed=seed,limit=40)
            record("sampling",f"T={t} p={p}",answer)

    pairs=[
        ("Help. My card was charged twice.","Classify 'My card was charged twice' as Billing, Technical or Account. Return one label only."),
        ("Do something with Rita, Python, 2 years.","Return only JSON with name, skills (array) and years_experience (integer) for Rita, Python, 2 years."),
        ("Explain this: My parcel is late.","Reply to 'My parcel is late' in one sentence under 20 words. Apologise and request the order ID without promising a date.")]
    for i,pair in enumerate(pairs,1):
        for label,prompt in zip(("bad","rewrite"),pair):
            record("rewrite",f"{i}-{label}",ask(model,prompt))

if __name__=="__main__":
    run()
