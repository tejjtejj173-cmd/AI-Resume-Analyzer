import streamlit as st
import pandas as pd
from pypdf import PdfReader

st.title("AI Resume Analyzer")

jobs = pd.read_csv("jobs.csv")

st.subheader("Available Jobs")
st.dataframe(jobs)

st.subheader("Upload Your Resume")

resume = st.file_uploader("Upload Resume PDF", type=["pdf"])

if resume:
    st.success("Resume uploaded successfully!")

    reader = PdfReader(resume)
    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    st.subheader("Resume Text")
    st.write(text)

    st.subheader("Recommended Jobs")

    resume_text = text.lower()

    skills = ["python", "sql", "machine learning", "power bi", "data analysis"]

    results = []

    for index, job in jobs.iterrows():
        job_text = " ".join(job.astype(str)).lower()

        matched = 0

        for skill in skills:
            if skill in resume_text and skill in job_text:
                matched += 1

        score = int((matched / len(skills)) * 100)

        if score > 0:
            results.append((job["job_title"], score))

    results.sort(key=lambda x: x[1], reverse=True)

    for job_title, score in results:
        st.write(f"### {job_title} — {score}%")