import re

def chunk_text(text, size=2, overlap=1):
    if not 0 <= overlap < size:
        raise ValueError("overlap must be smaller than size")
    parts = re.split(r"(?<=[.?!।])\s+", text.strip())
    step = size - overlap
    chunks = []
    for start in range(0, len(parts), step):
        chunks.append(" ".join(parts[start:start + size]))
        if start + size >= len(parts):
            break
    return chunks

def chunk_document(text):
    chunks = []
    for section in re.split(r"^#\s*", text, flags=re.MULTILINE):
        if not section.strip():
            continue
        title, _, body = section.partition("\n")
        for chunk in chunk_text(body):
            chunks.append(f"{title.strip()}: {chunk}")
    return chunks

if __name__ == "__main__":
    from pathlib import Path
    text = Path("../data/data.txt").read_text(encoding="utf-8")
    for chunk in chunk_document(text):
        print(repr(chunk))