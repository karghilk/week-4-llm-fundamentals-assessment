"""Build an offline HTML report from recorded outputs, keeping human review separate."""
import base64,json
from pathlib import Path
from html import escape
import markdown

def read(name):
    return Path(name).read_text(encoding="utf8")
def data(name):
    return json.loads(read("results/"+name+".json"))
def md(s):
    return markdown.markdown(s,extensions=["tables"])
def table(headers,rows):
    def cell(v):
        return escape(str(v)).replace("\n","<br>")
    return "<table><thead><tr>"+"".join(f"<th>{h}</th>" for h in headers.split("|"))+"</tr></thead><tbody>"+"".join(
        "<tr>"+"".join(f"<td>{cell(v)}</td>" for v in row)+"</tr>" for row in rows)+"</tbody></table>"

def build():
    lab=data("lab")
    trials=data("toolkit")
    assert len(lab)==11 and len(trials)==91
    reviews=data("review") if Path("results/review.json").exists() else {}
    def group(g,v=None):
        return [r for r in trials if r["group"]==g and (v is None or r["variant"]==v)]
    def score(rows,key="correct"):
        count=sum(r[key] for r in rows)
        return f"{count}/{len(rows)} ({count/len(rows):.0%})"
    html="""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Week 4 · LLM fundamentals</title><style>
body{max-width:1080px;margin:auto;padding:4%;font:16px/1.55 system-ui;color:#17324a}
h1,h2,h3{line-height:1.2}h1{font-size:2.1em}h2{border-top:3px solid #00847d;padding-top:20px;margin-top:44px;color:#006860}
table{border-collapse:collapse;width:100%;font-size:.89em;margin:22px 0}td,th{padding:9px;border:1px solid #c9dbe2;vertical-align:top;text-align:left;overflow-wrap:anywhere}
th{background:#18374c;color:white}tr:nth-child(even),pre{background:#eff6f8}pre{white-space:pre-wrap;padding:16px}
img{max-width:650px;width:100%}a{color:#006860}summary{cursor:pointer;font-weight:bold}tr,img{break-inside:avoid}
@media print{body{font-size:11px}h2{break-before:page}details{display:none}th{color:black}}
</style><body><strong>WEEK 04 &nbsp; / &nbsp; INDIVIDUAL LAB</strong><h1>LLM fundamentals</h1>
<p>Can a small local model handle support work? This report separates a hosted API budget from local Qwen2.5-0.5B-Instruct Q4_K_M experiments. All customer and resume examples are synthetic.</p>"""
    html+=md(read("models.md").replace("# Model selection","## 01 · Model selection"))+md(read("results/tokens.md").replace("# Token","### Token"))
    html+="<h2>02 · Capabilities and limitations</h2><p>Greedy decoding, 4,096-token local window. Ratings range from 1 (wrong) through 3 (partly useful) to 5 (ready for this test). Ratings apply only to reviewed answers.</p>"
    rows=[]
    for key,r in lab.items():
        rating,note=reviews.get(key,["Pending",""])
        prompt=r["prompt"] if key!="Middle" else f"155 routine sentences + locker fact + 155 routine sentences. Ask for locker code ({r['usage']['prompt_tokens']} prompt tokens). Full input in lab.json."
        rows.append([key,prompt,r["result"],rating,note])
    html+=table("Test|Prompt|Result|Rating / 5|Review",rows)+md(read("safeguards.md"))
    html+="<h2>03 · Transformer mechanics</h2><pre>"+escape(read("results/attention.txt").split("Single output")[0])+"</pre>"
    html+='<img alt="Position encoding heatmap" src="data:image/png;base64,'+base64.b64encode(Path("results/positions.png").read_bytes()).decode()+'">'
    hf=data("huggingface")
    html+=table("Pipeline|Input|Prediction",[["BERT",hf["mask"],hf["bert"]["sequence"]],["GPT-2",hf["prefix"],hf["gpt2"]["generated_text"]]])+md(read("concepts.md").replace("# Six","### Six"))
    html+="<h2>04 · Prompt engineering toolkit</h2><p>Temperature 0. Both fields must match in the requested order, ignoring case and surrounding spaces. Missing fields earn no credit for that field. Examples are separate from the test set.</p>"
    versions=["v1","v2","v3"]
    html+=table("Version|Category|Priority|Both",[[v]+[score(group("ticket",v),k) for k in ["category_ok","priority_ok","correct"]] for v in versions])
    html+=table("Ticket|Gold|Basic|Structured|Few-shot",[[a["prompt"],a["expected"],a["result"],b["result"],c["result"]] for a,b,c in zip(*(group("ticket",v) for v in versions))])
    html+="<h3>Resume extraction</h3><p>JSON mode constrains syntax. Strict Pydantic validation checks types and keys. Exact match also checks the values and skill order.</p>"
    counts=[]
    for v in ["plain","JSON"]:
        rs=group("resume",v)
        counts.append([v,sum(r["status"]=="invalid JSON" for r in rs),sum(r["status"]=="invalid schema" for r in rs),sum(r["status"]!="valid" for r in rs),score(rs)])
    html+=table("Mode|Malformed|Schema only failures|Total invalid / 5|Exact",counts)
    html+=table("Resume|Expected JSON|Plain|JSON mode",[[a["prompt"],json.dumps(a["expected"]),a["result"],b["result"]] for a,b in zip(group("resume","plain"),group("resume","JSON"))])
    html+="<h3>Word problems</h3><p>Scoring requires a correct number after the final “Final:” marker. A missing marker counts as failure.</p>"
    html+=table("Problem|Gold|Direct "+score(group("math","direct"))+"|Think step by step "+score(group("math","step")),[[a["prompt"].split(" End with")[0],a["expected"],a["correct"],b["correct"]] for a,b in zip(group("math","direct"),group("math","step"))])
    html+="<h3>Creative sampling</h3><p>"+escape(group("sampling")[0]["prompt"])+" Seeds 31–35 are reused across conditions. The 0.7 / 0.95 group is the common baseline.</p>"
    stats=[]
    for v in dict.fromkeys(r["variant"] for r in group("sampling")):
        replies=[r["result"] for r in group("sampling",v)]
        stats.append([v,len(set(replies)),sum(len(x.split())<=10 for x in replies),"\n".join(replies)])
    html+=table("Settings|Distinct / 5|Within word limit / 5|Replies",stats)
    html+="<h3>Prompt repairs</h3>"+table("Original|Reply|Rewrite|New reply",[[a["prompt"],a["result"],b["prompt"],b["result"]] for a,b in zip(group("rewrite")[::2],group("rewrite")[1::2])])
    html+="<h3>Further revisions for cases 2 and 3</h3>"+table("System|User|JSON mode|Reply",[[r["system"],r["prompt"],r["json_mode"],r["result"]] for r in data("refinements")])
    if Path("observations.md").exists():
        html+=md(read("observations.md"))
    Path("Report.html").write_text(html+"</body></html>",encoding="utf8")
    print("Report built",stats)
if __name__=="__main__":
    build()
