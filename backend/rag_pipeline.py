from backend.vectorstore import get_retriever
from backend.extractor import extract_student_visa_entities


def retrieve(query: str, k: int = 5):
    retriever = get_retriever()
    return retriever(query, k)


def generate_answer(query: str, docs):
    if not docs:
        return "No relevant UK visa policy information found."

    combined_text = "\n\n".join(
        doc["content"] if isinstance(doc, dict) else str(doc)
        for doc in docs
    )

    answer = (
        "✅ Based on official UK Student Visa policy:\n\n"
        + combined_text
    )

    return answer


__all__ = [
    "retrieve",
    "generate_answer",
    "extract_student_visa_entities",
]

