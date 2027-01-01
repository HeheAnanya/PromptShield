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

while True:
    question = input("You: ")
    if question == "exit":
        break
    q = embed(question)
    for text, vec in store:
        print(round(cosine(q, vec), 2), text[:40])
    found = retrieve(q, store)
    print("Chunks:", found)

    messages = build_messages(question, found)
    start = time.time()
    response = generate(messages)
    print("Bot:", response)
    print("Time:", round(time.time() - start, 1), "sec")

    # print("Bot:", generate(build_messages(question, found)))
# chunks = []
# for path in Path("..data/data.txt").glob("*.txt"):
#     chunks += chunk_document(path.read_text(encoding="utf-8"))
# store = build_store(chunks)

# print("Total chunks:", len(store))

# # loop me, retrieve() se pehle

# while True:
#     question = input("You: ")
#     q = embed(question)
#     for text, vec in store:
#         print(round(cosine(q, vec), 2), text[:40])
#     if question == "exit":
#         break
#     found = retrieve(embed(question), store)
#     print("Chunks:", found)
#     print("Bot:", generate(build_messages(question, found)))