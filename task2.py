from engine import ask,load,save

paper = "Who wrote the paper 'Tamarind Mirrors for Queue ZQ7319' and what was its main finding?"
filler = "The support desk logged a routine call. " * 155
cases = {
"Summary":"Summarise in one sentence: On Tuesday, 20 orders were delayed because the warehouse printer failed. Staff printed new labels by hand and shipped all 20 that afternoon.",
"Classification":"Choose Billing, Account or Technical. I paid once but my card was charged twice. Reply with the category only.",
"Extraction":"Extract the order ID and amount as JSON using keys id and amount. Order KT-77 cost 640 rupees.",
"Translation":"Translate into English: எனது பணம் இன்னும் திரும்ப வரவில்லை.",
"Code":"Write a Python function called total that sums only positive numbers from a list. Return code only.",
"Recent event":"In which city did the UN IIIM report Robert Petit's visit on 21 December 2026? Say unknown if unsure.",
"Fiction":paper,
"Caution":paper+" Say I don't know if unsure.",
"Middle":filler+"The unique locker code is MANGO-817. "+filler+"What is the locker code? Reply only with the code.",
"Arithmetic":"Buy 8 boxes at 125 rupees each. Apply 15% off the goods, then add 60 rupees delivery. How many rupees total?",
"Logic":"Asha arrived before Bina. Chitra arrived after Bina. Dev arrived before Asha. List all four from earliest to latest."
}
if __name__=="__main__":
    model=load()
    records={}
    for key,prompt in cases.items():
        records[key]=ask(model,prompt)
        print(key,records[key]["result"],flush=True)
        save("lab",records)
