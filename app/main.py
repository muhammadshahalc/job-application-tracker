import streamlit as st 
from datetime import date
from db import insert_job_application

st.set_page_config(page_title="Job Application Tracker",layout="centered")
st.title("📄 Job Application Tracker")

with st.form("job_form"):
    company = st.text_input("Company Name")
    role = st.selectbox(
        "Job Role",
        [
            "AI Engineer",
            "Data Scientist",
            "Data Analyst",
            "Business Analyst",
            "ML Engineer",
            "Research Scientist",
            "Deep Learning Engineer",
            "Computer Vision Engineer",
            "NLP Engineer",
            "Other"           
        ]
    )
    applied_date = st.date_input("Applied Date",value=date.today())
    website = st.selectbox(
        "Applied Website",
        [
            "LinkedIn",
            "Indeed",
            "Naukri",
            "Glassdoor",
            "Internshala",
            "Hirect",
            "Company Website",
            "AngelList",
            "Other"  
        ]
    )

    status = st.selectbox(
        "Status",
        [
            "Applied",
            "Interview",
            "Offer",
            "Rejected",
            "Followed-Up",
            "Other"
        ]
    )

    notes = st.text_area("Notes (Optional)",height=100)

    submitted = st.form_submit_button("Submit")
    if submitted:
        if not company or not role or not website:
            st.error("Please fill all the fields.")
        else:
            insert_job_application(company,role,applied_date,website,status,notes)
            st.success("✅ Job application added successfully!")