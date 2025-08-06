import fitz
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def extract_text_from_pdf(pdf_file):
    doc= fitz.open(stream=pdf_file.read(), filetype="pdf")
    text=""
    for page in doc:
        text += page.get_text()
    return text

def get_gpt_response(resume_text,jd_text):
    prompt = f""" You are an expert in resume analysis.Given the resume and job description below, evaluate how well the resume matches the job description.
    Provide a score from 0 to 100 and give detailed suggestions to improve the resume.
    Resume: {resume_text}
    job description: {jd_text}
    
    Your response:
    """
    response= client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "You are an expert career coach and resume evaluater."},
            {"role": "user", "content": prompt}],
        temperature =0.4
    )
    return response.choices[0].message.content