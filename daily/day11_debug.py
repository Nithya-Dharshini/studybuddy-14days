import re
from studybuddy.kb import build_index
from studybuddy.rag import page_label

checks = {
    "What is a self-join?": r"(?i)self.?join",
    "What is the difference between WHERE and HAVING?": r"\bHAVING\b",
}

store = build_index()

for question, pattern in checks.items():
    print(f"\n--- {question}")
    hits = 0
    for rank, d in enumerate(store.similarity_search(question, k=1000), 1):
        text = " ".join(d.page_content.split())
        match = re.search(pattern, text)
        if match:
            start = max(0, match.start() - 60)
            print(f"rank {rank} | {d.metadata.get('source')} p.{page_label(d)} | {text[start:start + 200]}")
            hits += 1
            if hits == 5:
                break
    if hits == 0:
        print("Not found in the index")