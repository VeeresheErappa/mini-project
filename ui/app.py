import streamlit as st

st.set_page_config(page_title="UK Visa Eligibility Checker", layout="wide")

st.title("🇬🇧 UK Visa Eligibility Checker")
st.caption("AI-powered UK Student Visa Eligibility Screening")

st.subheader("Applicant Details")

passport_country = st.selectbox(
    "Passport issuing country",
    ["India", "USA", "UK", "Canada", "Australia"]
)

passport_issue = st.date_input("Passport issue date")

passport_expiry = st.date_input("Passport expiry date")

current_location = st.selectbox(
    "Current location",
    ["Outside the UK", "Inside the UK"]
)

purpose = st.selectbox(
    "Purpose of visit / stay",
    ["Study / placement / exam", "Tourism", "Work"]
)

travel_start = st.date_input("Planned travel start")

travel_end = st.date_input("Planned travel end")

st.divider()

if st.button("Check Eligibility"):
    st.success("Details submitted successfully")

    st.subheader("Submitted Information")

    st.write({
        "Passport country": passport_country,
        "Issue date": passport_issue,
        "Expiry date": passport_expiry,
        "Current location": current_location,
        "Purpose": purpose,
        "Travel start": travel_start,
        "Travel end": travel_end,
    })

    st.info("✅ Eligible for UK Student Visa (demo result)")

