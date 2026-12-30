from studybuddy.kb import build_index

questions = [
    "What is the difference between an inner join and a left outer join?",
    "What does a cross join return?",
    "Why would I use HAVING with GROUP BY?",
    "How is a window function different from GROUP BY?",
    "What does PARTITION BY do in a window function?",
]

store = build_index()

for number, question in enumerate(questions, 1):
    print(f"\n===== Q{number}: {question}")
    for rank, doc in enumerate(store.similarity_search(question, k=3), 1):
        print(f"\n[{rank}] {doc.metadata.get('source')} | page {doc.metadata.get('page_label')}")
        print(doc.page_content)