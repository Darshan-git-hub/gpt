import gradio as gr, ollama
M="qwen2.5:0.5b"
def gen(topic,tone,length):
    if not topic: return "Enter a topic."
    p=f"Write ~{length} word {tone} blog about: {topic}"
    r=ollama.chat(model=M,messages=[{"role":"user","content":p}])
    return r["message"]["content"]
gr.Interface(
    fn=gen,
    inputs=[gr.Text(label="Topic"),gr.Text(label="Tone"),gr.Text(label="Length")],
    outputs=gr.Textbox(lines=20,label="Generated Blog"),
    title="📝 Local Blog Generator (Ollama)",
    description="Enter topic, tone, and word length."
).launch(inbrowser=True)
