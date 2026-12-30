from studybuddy.kb import get_retriever

tests = [
    ("What does a cross join return?", "Cartesian product of rows"),
    ("Why would I use HAVING with GROUP BY?", "HAVING filters"),
]

settings = [("similarity k=2", 2, False),
            ("similarity k=6", 6, False),
            ("MMR k=6", 6, True)]

for question, answer_text in tests:
    print(f"\n===== {question}")
    for name, k, mmr in settings:
        docs = get_retriever(k=k, mmr=mmr).invoke(question)
        found = any(answer_text in d.page_content for d in docs)
        print(f"\n--- {name} | answer found: {found}")
        for rank, doc in enumerate(docs, 1):
            preview = doc.page_content[:70].replace("\n", " ")
            print(f"[{rank}] {doc.metadata.get('source')} p.{doc.metadata.get('page_label')} | {preview}")