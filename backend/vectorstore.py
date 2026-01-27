# backend/vectorstore.py

from pathlib import Path
import chromadb


DB_PATH = Path("data/chroma_db")


def get_retriever():
    client = chromadb.Client(
        chromadb.config.Settings(persist_directory=str(DB_PATH))
    )

    collection = client.get_or_create_collection("uk_policies")

    def retriever(query, k=5):
        results = collection.query(
            query_texts=[query],
            n_results=k,
        )

        docs = []
        for doc in results["documents"][0]:
            docs.append({"content": doc})

        return docs

    return retriever

