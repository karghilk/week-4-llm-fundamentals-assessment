"""Follow-up checks for two partially successful rewrites, outside the benchmark."""
from engine import ask,load,save
if __name__=="__main__":
    model=load()
    responses=[
        ask(model,"Rita uses Python and has 2 years of experience.",
            "Extract one JSON object only. Use keys name (string), skills (array of strings in order mentioned), years_experience (integer).",mode=True),
        ask(model,"My parcel is late.",
            "You are the parcel support agent. Speak directly to the customer. Reply in one sentence like this example: Sorry about the delay, could you share your order ID?")]
    save("refinements",responses)
    for r in responses:
        print(r["result"])
