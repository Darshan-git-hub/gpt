import gradio as gr,ollama
m = "qwen2.5:0.5b" 
from PyPDF2 import PdfReader
from docx import Document

def app(f , q = ""):
    file_name = getattr(f,"name"," ")
    if (file_name.lower().endswith(".pdf")):
        t = "\n ".join([p.extract_text() or " " for p in PdfReader(f).pages])
    elif(file_name.lower().endswith(".docx")):
        t = "\n ".join([p.text for p in Document(f).paragraphs if p.text.strip()])
    elif(file_name.lower().endswith(".txt")):
        with open(f, "r", encoding="utf-8") as text_file:
            t = text_file.read()
    else:
        return "Unsupport file"
    Summary = ollama.chat(model= m , messages=[{"role":"system" , "content" : "Your are a legal document Summarizer"},{"role":"user" , "content" :f"Summarize the text {t}"}])["message"]["content"].strip()
    if q or q.strip():
        answer = ollama.chat(model= m , messages=[{"role":"system" , "content" :f"Answer the user query based on these text {t}"},{"role":"user","content":f"user_query:{q}"}])["message"]["content"].strip()
        return f"---------Summary--------\n{Summary} \n\n ----------query answer------------\n{answer}"
    return f"---------Summary--------\n{Summary}"
gr.Interface(
    fn=app,
    inputs=[gr.File(type= "filepath"),gr.Textbox(lines=2,label="Ask querys (optional)")],
    outputs=gr.Textbox(lines=10,label="Generated report"),
    title="Legal Documents Analyser",
    description="here is the report"
).launch(inbrowser=True)