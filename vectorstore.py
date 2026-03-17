from dotenv import load_dotenv
from langchain_community.vectorstores import Chroma
from langchain_cohere import CohereEmbeddings
import os
from typing import List

# Load environment variables from .env file
load_dotenv()

EMBEDDINGS = CohereEmbeddings(cohere_api_key=os.getenv("COHERE_API_KEY"), model="embed-english-v3.0")

# Chroma uses a local persistent directory; change this if you want a custom path.
PERSIST_DIRECTORY = "./chroma_db"


def _get_vectorstore(namespace: str = "") -> Chroma:
    collection = namespace or "default"
    return Chroma(
        persist_directory=PERSIST_DIRECTORY,
        embedding_function=EMBEDDINGS,
        collection_name=collection,
    )


def store_in_chroma(chunks: List[str], namespace: str = ""):
    """Store text chunks in a local Chroma vector store."""
    vectorstore = _get_vectorstore(namespace)
    ids = [f"chunk_{i}" for i in range(len(chunks))]
    vectorstore.add_texts(texts=chunks, ids=ids)
    vectorstore.persist()


def search_in_chroma(query: str, top_k: int = 4, namespace: str = ""):
    """Search the Chroma vector store and return matching text chunks."""
    vectorstore = _get_vectorstore(namespace)
    results = vectorstore.similarity_search(query, k=top_k)

    matched_chunks = [doc.page_content for doc in results]
    return matched_chunks
