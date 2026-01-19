import streamlit as st
import sys
from pathlib import Path

# ----------------------------------------------------
# Add PROJECT ROOT to PYTHON PATH
# ----------------------------------------------------
PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

# ----------------------------------------------------
# Imports
# ----------------------------------------------------
from backend.rag import retrieve, generate_answer
from backend.extractor import extract_student_visa_entities

# ----------------------------------------------------
# Streamlit Config
# ----------------------------------------------------
st.set_page_config(
    page_title="SwiftVisa – AI Visa Eligibility Assistant",
    page_icon="🇬🇧",
    layout="wide"
)

st.title("🇬🇧 SwiftVisa – AI Visa Eligibility Assistant")
st.caption("UK Student Visa eligibility guidance using RAG")

# ----------------------------------------------------
# User Input
# ----------------------------------------------------
question = st.text_input(
    "Ask a UK Student Visa question",
    "What are the eligibility requirements for a UK Student Visa?"
)

k = st.slider("Number of policy references", 1, 5, 5)

# ----------------------------------------------------
# Button Action
# ----------------------------------------------------
if st.button("Check Eligibility"):
    with st.spinner("Retrieving policy information..."):
        docs = retrieve(question, k)

    with st.spinner("Generating answer..."):
        answer = generate_answer(question, docs)

    with st.spinner("Extracting eligibility entities..."):
        entities = extract_student_visa_entities(docs)

    # ---------------- Display ----------------
    st.subheader("✅ Answer")
    st.write(answer)

    st.subheader("📄 Retrieved Policy Evidence")
    for i, doc in enumerate(docs, 1):
        st.markdown(f"**Chunk {i}:**")
        st.write(doc)

    st.subheader("🎓 Student Visa – Eligibility Entities")
    st.json(entities)

