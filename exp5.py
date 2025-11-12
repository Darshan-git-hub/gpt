import gradio as gr, ollama
from PyPDF2 import PdfReader
from docx import Document
M = "qwen2.5:0.5b"
def app(f, q=""):
    n = getattr(f, "name", "").lower()
    if n.endswith(".pdf"):
        t = "\n".join(p.extract_text() or "" for p in PdfReader(f).pages)
    elif n.endswith(".docx"):
        t = "\n".join(p.text for p in Document(f).paragraphs if p.text.strip())
    elif n.endswith(".txt"):
        t = f.read().decode("utf-8")
    else:
        return "Unsupported file type."
    summary = ollama.chat(model=M, messages=[{"role":"user","content":f"You are a legal assistant. Summarize:\n{t}"}])["message"]["content"].strip()
    if q and q.strip():
        answer = ollama.chat(model=M, messages=[{"role":"user","content":f"Answer based only on the text below:\n{t}\n\nQuestion: {q}"}])["message"]["content"].strip()
        return f"---Summary---\n{summary}\n\n---Q&A---\nQ: {q}\nA: {answer}"
    return f"---Summary---\n{summary}"
gr.Interface(
    fn=app,
    inputs=[gr.File(file_types=[".pdf",".docx",".txt"]), gr.Textbox(lines=2, label="Ask (optional)")],
    outputs=gr.Textbox(lines=20),
    title="Legal Doc Summarizer (Ollama SDK)"
).launch(inbrowser=True)
