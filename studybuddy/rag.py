from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda, RunnablePassthrough
from studybuddy.llm import get_llm
from studybuddy.kb import get_retriever
from sentence_transformers import CrossEncoder

candidates = get_retriever(k=40)
reranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")


def retrieve(question, k=6):
    docs = candidates.invoke(question)
    scores = reranker.predict([(question, d.page_content) for d in docs])
    ranked = sorted(zip(scores, docs), key=lambda pair: pair[0], reverse=True)
    return [doc for _, doc in ranked[:k]]

rag_prompt = ChatPromptTemplate.from_messages([
    ("system",
     "Answer only from the context below. If the answer is not in it, "
     "reply exactly \"I don't know from these notes.\" and nothing else. "
     "Otherwise, end with the sources you used, copying their [file p.number] labels.\n\n"
     "Context:\n{context}"),
    ("human", "{question}"),
])


def page_label(doc):
    page = doc.metadata.get("page")
    return page + 1 if isinstance(page, int) else "-"


def format_docs(docs):
    return "\n\n".join(
        f"[{d.metadata.get('source')} p.{page_label(d)}]\n{d.page_content}"
        for d in docs
    )


answer_chain = (
    RunnablePassthrough.assign(context=lambda x: format_docs(x["docs"]))
    | rag_prompt
    | get_llm()
    | StrOutputParser()
)

rag_chain = (
    RunnableLambda(lambda q: {"question": q, "docs": retrieve(q)})
    | RunnablePassthrough.assign(answer=answer_chain)
)