from collections import Counter

from studybuddy.loaders import load_all
from studybuddy.kb import split_docs, get_embeddings

chunks = split_docs(load_all("data"))
print("Total chunks:", len(chunks))

for source, count in Counter(c.metadata.get("source") for c in chunks).items():
    print(source, "->", count)

print("First chunk metadata:", chunks[0].metadata)
print("Vector length:", len(get_embeddings().embed_query("What is a join?")))