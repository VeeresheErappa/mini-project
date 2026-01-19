def extract_student_visa_entities(docs):
    text = " ".join(docs).lower()

    return {
        "has_cas": "Yes" if "cas" in text else "No",
        "cas_reference_number": "",
        "education_provider_is_licensed": "Yes" if "licensed" in text else "No",
        "course_level": "Unknown",
        "course_full_time": "Yes" if "full-time" in text else "No",
        "course_start_date": "",
        "course_end_date": "",
        "course_duration_months": None,
        "meets_financial_requirement": "Yes" if "funds" in text else "No",
        "funds_held_for_28_days": "Unknown",
        "english_requirement_met": "Yes" if "english" in text else "No",
    }

