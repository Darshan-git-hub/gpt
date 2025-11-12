import ollama
import gradio as gr
import pandas as pd
M = "qwen2.5:0.5b"
c1 = pd.read_csv("ecommerce_faq.csv")
c2 = pd.read_csv("products.csv")
c3 = pd.read_csv("reviews.csv")
data = f"""
FAQ : \n {c1.to_string(index=False)} \n\n
Products : \n {c2.to_string(index=False)}\n\n
reviews : \n {c3.to_string(index=False)}
"""
def genarate(query):
    p = f"""You are an  ecommerce assistant ,
      Using the given data and answer the user queries , 
      And also based on the review suggest wheather to buy it or not at the end.
      {data}.
      \n\n users query :{query}"""
    result =  ollama.chat(model=M,options={"gpu_layers": 4}
                          ,messages=[{"role":"user" , "content":p}])
    ["message"]["content"].strip()
    return result
gr.Interface(
    fn=genarate,
    inputs=gr.Textbox(lines=1,label="hii , I am your ecom assistance ,tell me ur queries"),
    outputs=gr.Textbox(lines=15,label="Genearted report"),
    title="Ecommerce Chatbot",
).launch(inbrowser=True) 