import math

def cosine(a, b):     #Cosine Similarity
    dot = sum(x * y for x, y in zip(a, b))
    norm = math.hypot(*a) * math.hypot(*b)
    if norm:
        return dot / norm
    return 0.0

def retrieve(query_vec, store, top_k=2, threshold=0.35):
    scored = [(cosine(query_vec, vec), text) for text, vec in store]
    scored.sort(reverse=True)
    results = []
    for score, text in scored[:top_k]:
        if score >= threshold:
            results.append(text)
    return results
