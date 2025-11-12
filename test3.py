import ollama
from PyPDF2 import PdfReader
from docx import Document
import gradio as gr
M = "qwen2.5:0.5b"
def read_files(f):
    name =  getattr(f,"name"," ")
    if name.lower().endswith(".pdf"):
         return "\n".join([p.extract_text() or "" for p in PdfReader(f).pages])
    elif (name.lower().endswith(".docx")):
        return "\n".join([p.text for p in Document(f).paragraphs if p.text.strip()])
    elif (name.lower().endswith(".txt")):
        with open(f,'r',encoding = "utf-8") as file_name:
            return file_name.read()
    else:
        return "Unsupported file"
    
def app(file,q = ""):
    content = ""
    for f in file:
        text = read_files(f)
        content+=f"The file {getattr(f,'name',' ')} and the contents \n{text}"
    summary = ollama.chat(model= M,messages=[{"role":"system","content":"You are document Summarizer"},
                                             {"role":"user","content":content}])["message"]["content"].strip()
    if q or q.strip():
        answer = ollama.chat(model= M,messages=[{"role":"system","content":f"Use the data to answer the users query \n Data : {content}"},
                                             {"role":"user","content":f"users query : {q}"}])["message"]["content"].strip()
        return f"""-------summary--------\n{summary} \n\n ----------Query answer ----------\n{answer}"""
    
    return f"""-------summary--------\n{summary}"""
gr.Interface(
    fn= app,
    inputs = [
        gr.File(type = "filepath" ,label="Choose Your file:",file_count="multiple"),
        gr.Textbox(lines=2,label="Enter If there is any query")
    ],
    outputs = gr.Textbox(lines=15 , label= "Genrated report"),
    title= "Document Summarizer",
    description = "This a document summerizer"
).launch()