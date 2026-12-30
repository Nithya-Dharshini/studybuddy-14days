from studybuddy.kb import build_index

store = build_index()

checks = [
    ("Why would I use HAVING with GROUP BY?", "HAVING"),
    ("What does a cross join return?", "Cartesian"),
]

for question, word in checks:
    print(f"\n===== {question} (chunks containing '{word}')")
    results = store.similarity_search(question, k=126)
    matches = [(r, d) for r, d in enumerate(results, 1) if word in d.page_content]
    print("Matches found:", len(matches))
    for rank, doc in matches[:3]:
        print(f"\nRank {rank} | {doc.metadata.get('source')} | page {doc.metadata.get('page_label')}")
        print(doc.page_content)