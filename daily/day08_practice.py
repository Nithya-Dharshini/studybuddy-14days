import time
from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader, WebBaseLoader, TextLoader
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.llm import get_llm

pdf = PyPDFLoader(str(next(Path("data").glob("Window*.pdf")))).load()
web = WebBaseLoader("https://en.wikipedia.org/wiki/SQL").load()
txt = TextLoader("data/sql_notes.txt", encoding="utf-8").load()

for name, docs in [("PDF", pdf), ("Web", web), ("Text", txt)]:
    print(name, len(docs), docs[0].metadata)

prompt = ChatPromptTemplate.from_template("Summarise for a beginner in 5 bullets:\n\n{text}")
summarise = prompt | get_llm() | StrOutputParser()

def stuff(text):
    return summarise.invoke({"text": text[:8000]})

def map_reduce(docs):
    parts = summarise.batch([{"text": d.page_content} for d in docs], config={"max_concurrency": 2})
    return summarise.invoke({"text": "\n\n".join(parts)})

full_pdf = "\n\n".join(d.page_content for d in pdf)
print("PDF characters:", len(full_pdf))

for label, job in [
    ("Stuff, web page", lambda: stuff(web[0].page_content)),
    ("Stuff, PDF", lambda: stuff(full_pdf)),
    ("Map-reduce, PDF", lambda: map_reduce(pdf)),
]:
    start = time.perf_counter()
    result = job()
    print(f"\n=== {label}: {time.perf_counter() - start:.1f}s ===\n{result}")