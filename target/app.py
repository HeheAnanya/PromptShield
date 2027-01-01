from pathlib import Path
import ollama
from chunks import chunk_document
from embedding import embed, build_store
from retrieval import retrieve, cosine
from prompt import build_messages
import time

def generate(messages, model="gemma3:4b", temperature=0):
    response = ollama.chat(model=model, messages=messages,
                           options={"temperature": temperature,"num_predict": 200, "num_ctx": 2048})
    return response["message"]["content"].strip()

DOCS = Path(__file__).resolve().parent.parent / "data"

chunks = []
for path in DOCS.glob("*.txt"):
    chunks += chunk_document(path.read_text(encoding="utf-8"))
if not chunks:
    raise SystemExit(f"No documents found in {DOCS}")
store = build_store(chunks)
print("Total chunks:", len(store))

def main():
    while True:
        question = input("You: ")
        if question == "exit":
            break
        found = retrieve(embed(question), store)
        messages = build_messages(question, found)
        start = time.time()
        print("Bot:", generate(messages))
        print("Time:", round(time.time() - start, 1), "sec")

if __name__ == "__main__":
    main()

