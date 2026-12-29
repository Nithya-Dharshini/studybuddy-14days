from functools import lru_cache

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

def split_docs(docs, chunk_size=500, chunk_overlap=100):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size, chunk_overlap=chunk_overlap
    )
    return splitter.split_documents(docs)

@lru_cache(maxsize=1)  # load the model only once
def get_embeddings():
    return HuggingFaceEmbeddings(model_name=MODEL_NAME)