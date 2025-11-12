import ollama
M="qwen2.5:0.5b"
knowledge_base={
 "cold":{"keywords":["sneeze","runny nose","congestion","cough"],"advice":"It may be a common cold. Rest, drink warm fluids, and consider OTC remedies."},
 "flu":{"keywords":["fever","body ache","chills","fatigue"],"advice":"It may be the flu. Stay hydrated, rest, and monitor your temperature."},
 "migraine":{"keywords":["headache","nausea","sensitivity to light","sensitivity to sound"],"advice":"May be a migraine. Rest in a quiet, dark room and consider pain relief."},
 "indigestion":{"keywords":["stomach pain","nausea","bloating","heartburn"],"advice":"May be indigestion. Avoid spicy food and try light meals."}
}
print("🩺 Medical Assistant (type exit to quit)\n")
while True:
    s=input("Symptoms: ").lower().strip()
    if s in ("exit","quit"): break
    for k,v in knowledge_base.items():
        if any(w in s for w in v["keywords"]):
            print("\nSuggestion:",v["advice"],"\n"); break
    else:
        p=f"You are a medical assistant. Analyze: {s} — give cause, home care, and disclaimer."
        resp = ollama.chat(model=M, messages=[{"role":"user","content":p}])
        out = resp["message"]["content"].strip()
        print("\nAssistant:", out, "\n")