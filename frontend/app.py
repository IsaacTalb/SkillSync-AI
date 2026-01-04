import streamlit as st
import requests

st.set_page_config(page_title="SkillSync AI", layout="centered")

st.title("📄 SkillSync AI")
st.subheader("AI Resume Screener & Job Matcher")

resume = st.file_uploader("Upload Resume (PDF)", type="pdf")
job_desc = st.text_area("Paste Job Description")

if st.button("Analyze"):
    if resume and job_desc:
        response = requests.post(
            "http://localhost:8000/match",
            files={"resume": resume},
            data={"job_description": job_desc}
        )

        result = response.json()

        st.success(f"Match Score: {result['match_score']}")
        st.write("✅ Resume Skills:", result["resume_skills"])
        st.write("📌 Job Skills:", result["job_skills"])
        st.write("❌ Missing Skills:", result["missing_skills"])
        st.write("💡 Resume Improvement Suggestions")
        for s in result["suggestions"]:
            st.info(s)
    else:
        st.warning("Please upload resume and job description.")
 