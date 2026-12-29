from itertools import combinations

import numpy as np
from transformers import AutoTokenizer

from studybuddy.kb import MODEL_NAME, get_embeddings, split_docs
from studybuddy.loaders import load_all

docs = load_all("data")
tok = AutoTokenizer.from_pretrained(MODEL_NAME)

for size in (300, 1000, 2000):
    chunks = split_docs(docs, size, size // 5)
    texts = [c.page_content.strip() for c in chunks]
    cut = sum(not t.endswith((".", "?", "!", ";")) for t in texts)
    long = sum(len(tok.encode(t)) > 256 for t in texts)
    print(f"\nsize={size}: {len(chunks)} chunks, {cut} end mid-sentence, {long} over 256 tokens")
    print("SAMPLE END:", texts[0][-150:])

sentences = [
    "A JOIN combines rows from two tables.",
    "GROUP BY collects rows that share a value.",
    "Window functions calculate across related rows.",
    "I will join two friends at the table for dinner.",  # trap: similar words
    "Puppies love to play in the park.",
    "The tax filing deadline is next month.",
]
vectors = get_embeddings().embed_documents(sentences)

def cosine(x, y):
    return np.dot(x, y) / (np.linalg.norm(x) * np.linalg.norm(y))

print()
for i, j in combinations(range(len(sentences)), 2):
    print(f"{cosine(vectors[i], vectors[j]):.3f} | {sentences[i]} | {sentences[j]}")