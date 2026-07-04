import streamlit as st

from parser import extract_text_from_pdf
from analyzer import calculate_ats_score
from utils import detect_resume_sections, extract_skills


def show_ui():
    st.markdown("""
    <style>
    .main{padding-top:2rem;}
    .title{font-size:46px;font-weight:700;color:#2563EB;text-align:center;}
    .subtitle{text-align:center;color:#6B7280;font-size:18px;margin-bottom:30px;}
    .card{background:#F8FAFC;padding:18px;border-radius:12px;border:1px solid #E5E7EB;}
    div.stButton>button{width:100%;height:50px;font-size:18px;font-weight:bold;border-radius:10px;}
    </style>
    """, unsafe_allow_html=True)

    st.markdown('<div class="title">📄 AI Resume Analyzer</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Upload a resume and compare it with a job description.</div>', unsafe_allow_html=True)

    c1,c2,c3=st.columns(3)
    with c1:
        st.markdown('<div class="card"><h4>📄 Resume Parsing</h4><p>Extract text from PDF resumes.</p></div>',unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="card"><h4>🎯 ATS Score</h4><p>Keyword matching against a job description.</p></div>',unsafe_allow_html=True)
    with c3:
        st.markdown('<div class="card"><h4>💡 Suggestions</h4><p>Improve your resume.</p></div>',unsafe_allow_html=True)

    st.markdown("### Upload Resume")
    uploaded_resume = st.file_uploader("Choose a PDF", type=["pdf"])

    st.markdown("### Job Description")
    job_description = st.text_area(
        "Paste the job description",
        height=220,
        placeholder="Paste the complete job description here..."
    )

    if st.button("🚀 Analyze Resume"):
        if uploaded_resume is None:
            st.warning("Please upload a resume.")
            return

        if not job_description.strip():
            st.warning("Please paste the job description.")
            return

        with st.spinner("Analyzing resume..."):
            resume_text = extract_text_from_pdf(uploaded_resume)

            if resume_text.startswith("Error while reading PDF"):
                st.error(resume_text)
                return

            result = calculate_ats_score(resume_text, job_description)
            sections = detect_resume_sections(resume_text)
            skills = extract_skills(resume_text)

        st.success("Analysis Complete!")

        st.metric("ATS Score", f'{result["score"]}%')

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("✅ Matched Keywords")
            if result["matched_keywords"]:
                st.write(", ".join(result["matched_keywords"]))
            else:
                st.info("No matched keywords found.")

            st.subheader("💻 Skills Found")
            if skills:
                st.write(", ".join(skills))
            else:
                st.info("No common technical skills detected.")

        with col2:
            st.subheader("❌ Missing Keywords")
            if result["missing_keywords"]:
                st.write(", ".join(result["missing_keywords"]))
            else:
                st.success("No missing keywords.")

            st.subheader("📑 Resume Sections")
            if sections:
                st.write(", ".join(sections))
            else:
                st.info("No standard sections detected.")

        st.subheader("💡 Suggestions")
        for suggestion in result["suggestions"]:
            st.write("•", suggestion)

        with st.expander("View Extracted Resume Text"):
            st.text_area(
                "Extracted Text",
                value=resume_text,
                height=300,
                disabled=True
            )
