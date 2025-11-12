import ollama
M = "qwen2.5:0.5b"
EX = [
  ("My order #84721 arrived with a cracked mug. What should I do?",
   "Sorry about the damaged mug. I can arrange a replacement or a refund — please confirm and share a photo."),
  ("I was charged twice for my subscription this month.",
   "Thanks — I see two charges. I've initiated a refund for the duplicate; it should appear in 3–5 business days."),
  ("The tracking shows delivered but I didn’t receive my package.",
   "Sorry you didn't receive it. I'll contact the carrier to open a trace. If not found in 48 hours, we'll replace or refund.")
]

p="\n\n".join(f"Customer: {a}\nAgent: {b}" for a,b in EX)
q=input("Customer: ")
r=ollama.chat(model=M,messages=[{"role":"system","content":"Polite support agent."},{"role":"user","content":f"{p}\n\nCustomer: {q}\n\nReply:"}])
print("\nReply:\n",r["message"]["content"].strip())