def retrieve(query: str, k: int = 5):
    """
    Dummy retrieval for now (replace with Chroma later)
    """
    return [
        "You must have a Confirmation of Acceptance for Studies (CAS).",
        "You must study a full-time course at a licensed sponsor.",
        "You must show sufficient funds for tuition and living costs.",
        "You must meet the English language requirement.",
        "You must not fall for refusal under immigration rules.",
    ][:k]


def generate_answer(query: str, docs):
    return " ".join(docs)

