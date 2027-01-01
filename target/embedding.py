import ollama

def embed(text):
    response = ollama.embed(model="bge-m3", input=text)
    return response["embeddings"][0]

def build_store(chunks):
    return [(chunk, embed(chunk)) for chunk in chunks]