import ollama
M="qwen2.5:0.5b"
U=[("Alice",["Inception","Interstellar","The Matrix"]),
   ("Bob",["Pride and Prejudice","Little Women","Emma"]),
   ("Charlie",["Avengers","Iron Man","Spider-Man"])]

def ask(p):
 r=ollama.chat(model=M,messages=[{"role":"system","content":"List 5 movie titles only."},{"role":"user","content":p}])
 return r["message"]["content"]

print("🎬 Movie Recommender\n")
for n,l in U:
 print(f"{n}: {', '.join(l)}\n{ask(f'''{n} likes {', '.join(l)}. Recommend 5 NEW similar movies.''')}\n")

q=input("Your movie preference: ")
print("\nRecommendations:\n"+ask(f"User likes {q}. Recommend 5 similar but different movies."))