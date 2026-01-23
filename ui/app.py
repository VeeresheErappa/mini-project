# ui/app.py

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
from backend.rag_pipeline import (
    retrieve,
    extract_student_visa_entities,
)

# ----------------------------------------------------
# Streamlit Config
# ----------------------------------------------------
st.set_page_config(
    page_title="SwiftVisa – AI Visa Eligibility Assistant",
    page_icon="🇬🇧",
    layout="wide",
)

st.title("🇬🇧 SwiftVisa – AI Visa Eligibility Assistant")
st.caption("Policy-grounded visa eligibility guidance")

# ----------------------------------------------------
# Applicant Information
# ----------------------------------------------------
st.subheader("Common Applicant Information")

col1, col2 = st.columns(2)

with col1:
    full_name = st.text_input("Full Name (as per passport)")
    dob = st.date_input("Date of Birth")
    nationality = st.text_input("Nationality")
    passport_country = st.text_input("Passport issuing country")
    passport_issue = st.date_input("Passport issue date")
    passport_expiry = st.date_input("Passport expiry date")

with col2:
    current_location = st.selectbox(
        "Current location",
        ["Outside the UK", "Inside the UK"]
    )
    purpose = st.selectbox(
        "Purpose of visit / stay",
        ["Study / placement / exam"]
    )
    travel_start = st.date_input("Planned travel start")
    travel_end = st.date_input("Planned travel end")
    funds = st.number_input(
        "Funds available (GBP)",
        min_value=0.0,
        step=100.0
    )
    english_met = st.selectbox(
        "Do you meet the required English proficiency?",
        ["Yes", "No"]
    )

# ----------------------------------------------------
# Policy Question
# ----------------------------------------------------
st.subheader("Visa Policy Check")

question = st.text_input(
    "Ask a UK Student Visa question",
    "What are the eligibility requirements for a UK Student Visa?"
)

k = st.slider("Number of policy references", 1, 10, 5)

# ----------------------------------------------------
# Button
# ----------------------------------------------------
if st.button("Check Eligibility"):
    with st.spinner("Retrieving policy documents..."):
        docs = retrieve(question, k)

    with st.spinner("Extracting eligibility entities..."):
        entities = extract_student_visa_entities(docs)

        # Override with user inputs
        entities["meets_financial_requirement"] = "Yes" if funds >= 20000 else "No"
        entities["english_requirement_met"] = english_met
        entities["course_full_time"] = "Yes"

    st.success("Eligibility evaluation complete")

    # ------------------------------------------------
    # Results
    # ------------------------------------------------
    st.subheader("🧾 Student Visa – Eligibility Entities")
    st.json(entities)

    st.subheader("📄 Retrieved Policy Evidence")
    for i, doc in enumerate(docs, 1):
        st.markdown(f"**Document {i}**")
        st.write(doc.get("content", "")[:600])

