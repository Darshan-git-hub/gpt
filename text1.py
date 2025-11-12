import ollama
import gradio as gr

# Model name
MODEL = "qwen2.5:0.5b"

# Sample users and their liked movies
users = {
    "Alice": ["Inception", "Interstellar", "The Matrix"],
    "Bob": ["Pride and Prejudice", "Little Women", "Emma"],
    "Charlie": ["Avengers", "Iron Man", "Spider-Man"],
}
def ask(prompt):
    result= ollama.chat(model=MODEL , 
    messages=[
        {"role":"system","content":"list 5 similar NEW movies"},
        {"role":"user","content":prompt}])
    ["message"]["content"].strip()
    return result
def rec(c,custom):
    if c != "Custom":
        prompt = f"{c} liked {users[c]} . suggest similar movie"
        r = ask(prompt)
        return r
    else:
        if not custom.strip():
            return "Enter the custom Movie name"
        prompt = f"{c} user likes {custom}.suggest similar movie"
        r = ask(prompt)
        return r
description_md = """
### 🎬 Movie Recommendation Assistant

This app suggests **5 similar new movies** based on the selected user’s movie preferences or a custom input.

#### 👤 Predefined Users:
- **Alice** → `Inception`, `Interstellar`, `The Matrix`
- **Bob** → `Pride and Prejudice`, `Little Women`, `Emma`
- **Charlie** → `Avengers`, `Iron Man`, `Spider-Man`

#### 🧠 Custom Mode:
Select **Custom** and enter your own movie name to get recommendations.

---

💡 **Model Used:** `qwen2.5:0.5b`
"""
gr.Interface(fn=rec,
             inputs= [
                 gr.Dropdown(["Alice","Bob","Charlie","Custom"],label="select the user"),
                 gr.Textbox(lines=3,label = "Enter a custom movie")
             ],
             outputs = gr.Textbox(lines = 15 , label = "Similar movies"),
             description=f"{description_md}",
             title="movie recommendation"
             ).launch()