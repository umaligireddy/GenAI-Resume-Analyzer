from dotenv import load_dotenv
import streamlit as st
from resume_utils import extract_text_from_pdf, get_gpt_response
import os

st.set_page_config(page_title="Resume Analyzer", layout="centered")
st.title("📝 Gen AI Resume Analyzer")

resume_file = st.file_uploader("Upload your resume (PDF )", type=["pdf"])
job_description = st.text_area("Paste the job description here")

if st.button("Analyze") and resume_file and job_description:
    with st.spinner("Extracting and analyzing..."):
        resume_text = extract_text_from_pdf(resume_file)
        response = get_gpt_response(resume_text, job_description)
    st.success("Analysis Completed")
    st.markdown("### GPT Analysis Result")
    st.write(response)
else:
    st.warning("Please upload the resume and paste the job description ")

