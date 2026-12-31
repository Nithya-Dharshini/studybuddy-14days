from studybuddy.rag import rag_chain, page_label

questions = [
    # should be answered
    "What is a cross join?",
    "What is an inner join?",
    "What is a left outer join?",
    "What is a self-join?",
    "What is the difference between WHERE and HAVING?",
    # should get "I don't know"
    "What is a transformer?",
    "What is the capital of France?",
]

for i, q in enumerate(questions, 1):
    result = rag_chain.invoke(q)
    pages = sorted({f"{d.metadata.get('source')} p.{page_label(d)}" for d in result["docs"]})
    print(f"\n--- Q{i}: {q}")
    print(result["answer"])
    print("Retrieved:", pages)