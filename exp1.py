import ollama,pandas as pd
M = "qwen2.5:0.5b"
c1= pd.read_csv("ecommerce_faq.csv")
c2 = pd.read_csv("products.csv")
c3 = pd.read_csv("reviews.csv")
userquery = input('I am your  ecommerce assistant. Enter the query :')
data = f"""
     \n\n FAQ : \n {c1.to_string(index=False)}.
     \n\n Products : \n {c2.to_string(index=False)}.
     \n\n Reviews : \n {c3.to_string(index=False)}
    """
result = ollama.chat(
    model = M,
    messages = [{"role":"user",
                "content":f"You are an  ecommerce assistant , using the given details answer the user queries .{data} .\n\n User query : {userquery}"}])
print(result["message"]["content"].strip())