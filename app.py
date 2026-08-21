import os
import re
import streamlit as st
from streamlit_echarts import st_echarts

from main import run_resume_review

# --------------------------------------------------
# Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="🤖",
    layout="wide",
)

# --------------------------------------------------
# Global Styling
# --------------------------------------------------

st.markdown("""
<style>

/* ---------------- App ---------------- */

.stApp{
    background:linear-gradient(180deg,#F8FAFC 0%,#EEF2FF 100%);
}

/* ---------------- Sidebar ---------------- */

section[data-testid="stSidebar"]{
    border-right:1px solid rgba(150,150,150,.15);
}

/* ---------------- Hero ---------------- */

.hero{
    background:linear-gradient(90deg,#0F172A,#1E3A8A);
    color:white;
    padding:30px;
    border-radius:18px;
    text-align:center;
    margin-bottom:30px;
    box-shadow:0 8px 24px rgba(0,0,0,.12);
}

.hero h1{
    font-size:3rem;
    margin-bottom:8px;
}

.hero p{
    color:#E5E7EB;
    font-size:1.1rem;
    margin-bottom:0;
}

/* ---------------- Cards ---------------- */

div[data-testid="stVerticalBlock"] > div:has(div[data-testid="stFileUploader"]){
    padding:18px;
    border-radius:14px;
    border:1px solid rgba(0,0,0,.08);
    background:white;
}

textarea{
    border-radius:12px !important;
}

/* ---------------- Button ---------------- */

div.stButton > button{
    height:52px;
    font-size:18px;
    font-weight:600;
    border-radius:12px;
}

/* ---------------- Metrics ---------------- */

div[data-testid="metric-container"]{
    border-radius:12px;
    padding:12px;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# Sidebar
# --------------------------------------------------

with st.sidebar:

    st.title("🤖 AI Resume Analyzer")

    st.caption("AI-powered ATS Resume Analysis")

    st.divider()

    st.subheader("✨ Features")

    st.markdown("""
- 📄 Resume Parsing
- 🎯 ATS Match Score
- 💪 Strength Analysis
- ❌ Missing Skills
- 💡 Resume Suggestions
- 🤖 AI Recommendations
""")

    st.divider()

    st.subheader("⚙️ Tech Stack")

    st.markdown("""
- CrewAI
- Groq (Llama 3.3 70B)
- Streamlit
- PyPDF
""")

    st.divider()

    st.info(
        "💡 Upload a PDF resume and paste the complete Job Description for the most accurate ATS analysis."
    )

# --------------------------------------------------
# Hero Section
# --------------------------------------------------

st.markdown("""
<div class="hero">
    <h1>🤖 AI Resume Analyzer</h1>
    <p>
        Analyze your resume against any Job Description using AI,
        identify missing skills, improve ATS compatibility,
        and receive actionable recommendations.
    </p>
</div>
""", unsafe_allow_html=True)

# --------------------------------------------------
# Upload Section
# --------------------------------------------------

left, right = st.columns(2)

with left:

    with st.container(border=True):

        st.subheader("📄 Resume")

        uploaded_file = st.file_uploader(
            "Upload your Resume (PDF)",
            type=["pdf"],
        )

        if uploaded_file:

            st.success(f"✅ {uploaded_file.name}")

            st.caption(
                f"File Size : {uploaded_file.size/1024:.1f} KB"
            )

with right:

    with st.container(border=True):

        st.subheader("💼 Job Description")

        job_description = st.text_area(
            "Paste the complete Job Description",
            height=280,
        )

# --------------------------------------------------
# Analyze Button
# --------------------------------------------------

c1, c2, c3 = st.columns([1,2,1])

with c2:

    analyze = st.button(
        "🚀 Analyze Resume",
        type="primary",
        use_container_width=True,
    )

# --------------------------------------------------
# Analysis
# --------------------------------------------------

if analyze:

    if uploaded_file is None:

        st.error("Please upload your resume.")

    elif not job_description.strip():

        st.error("Please paste a Job Description.")

    else:

        temp_pdf_path = "temp_resume.pdf"

        with open(temp_pdf_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        with st.status(
            "🤖 AI is analyzing your resume...",
            expanded=True,
        ) as status:

            st.write("📄 Extracting Resume...")
            st.write("🔍 Matching with Job Description...")
            st.write("🤖 Running AI Analysis...")

            analysis_result = run_resume_review(
                temp_pdf_path,
                job_description,
            )

            status.update(
                label="✅ Analysis Completed",
                state="complete",
                expanded=False,
            )

        analysis_text = str(analysis_result)

        score_match = re.search(
            r"ATS Match Score:\s*(\d+)%",
            analysis_text,
        )

        score = (
            int(score_match.group(1))
            if score_match
            else 0
        )

                st.divider()

        # ==================================================
        # ATS Dashboard
        # ==================================================

        st.markdown("## 📊 ATS Analysis Dashboard")

        gauge_col, metric_col = st.columns([1.2, 1])

        # ---------------- Gauge ---------------- #

        with gauge_col:

            with st.container(border=True):

                st.subheader("🎯 ATS Match Score")

                if score >= 80:
                    gauge_color = "#22C55E"   # Green
                    verdict = "Excellent"
                elif score >= 60:
                    gauge_color = "#F59E0B"   # Orange
                    verdict = "Good"
                else:
                    gauge_color = "#EF4444"   # Red
                    verdict = "Needs Improvement"

                gauge_option = {
                    "series": [
                        {
                            "type": "gauge",
                            "min": 0,
                            "max": 100,
                            "progress": {
                                "show": True,
                                "width": 18,
                                "itemStyle": {
                                    "color": gauge_color
                                }
                            },
                            "axisLine": {
                                "lineStyle": {
                                    "width": 18
                                }
                            },
                            "pointer": {
                                "width": 5
                            },
                            "detail": {
                                "formatter": "{value}%",
                                "fontSize": 28,
                                "fontWeight": "bold"
                            },
                            "data": [
                                {
                                    "value": score
                                }
                            ]
                        }
                    ]
                }

                st_echarts(
                    options=gauge_option,
                    height="320px",
                )

        # ---------------- Metrics ---------------- #

        with metric_col:

            with st.container(border=True):

                st.subheader("📌 Summary")

                st.metric(
                    "🎯 ATS Score",
                    f"{score}%"
                )

                if score >= 80:
                    st.success("🟢 Excellent Resume Match")
                elif score >= 60:
                    st.warning("🟡 Good Match")
                else:
                    st.error("🔴 Needs Improvement")

                st.metric(
                    "🏆 Target",
                    "80%+"
                )

                st.info(
                    "A score above **80%** usually indicates strong ATS compatibility."
                )

        st.toast("🎉 Resume Analysis Completed Successfully!")

        st.markdown("---")

        st.divider()

        # ==================================================
        # ATS Dashboard
        # ==================================================

        st.markdown("## 📊 ATS Analysis Dashboard")

        gauge_col, metric_col = st.columns([1.2, 1])

        # ---------------- Gauge ---------------- #

        with gauge_col:

            with st.container(border=True):

                st.subheader("🎯 ATS Match Score")

                if score >= 80:
                    gauge_color = "#22C55E"   # Green
                    verdict = "Excellent"
                elif score >= 60:
                    gauge_color = "#F59E0B"   # Orange
                    verdict = "Good"
                else:
                    gauge_color = "#EF4444"   # Red
                    verdict = "Needs Improvement"

                gauge_option = {
                    "series": [
                        {
                            "type": "gauge",
                            "min": 0,
                            "max": 100,
                            "progress": {
                                "show": True,
                                "width": 18,
                                "itemStyle": {
                                    "color": gauge_color
                                }
                            },
                            "axisLine": {
                                "lineStyle": {
                                    "width": 18
                                }
                            },
                            "pointer": {
                                "width": 5
                            },
                            "detail": {
                                "formatter": "{value}%",
                                "fontSize": 28,
                                "fontWeight": "bold"
                            },
                            "data": [
                                {
                                    "value": score
                                }
                            ]
                        }
                    ]
                }

                st_echarts(
                    options=gauge_option,
                    height="320px",
                )

        # ---------------- Metrics ---------------- #

        with metric_col:

            with st.container(border=True):

                st.subheader("📌 Summary")

                st.metric(
                    "🎯 ATS Score",
                    f"{score}%"
                )

                if score >= 80:
                    st.success("🟢 Excellent Resume Match")
                elif score >= 60:
                    st.warning("🟡 Good Match")
                else:
                    st.error("🔴 Needs Improvement")

                st.metric(
                    "🏆 Target",
                    "80%+"
                )

                st.info(
                    "A score above **80%** usually indicates strong ATS compatibility."
                )

        st.toast("🎉 Resume Analysis Completed Successfully!")

        st.markdown("---")

        # ---------------- AI Report ---------------- #
        with st.container(border=True):

            st.subheader("📋 AI Resume Analysis Report")

            st.markdown(analysis_text)

        st.download_button(
            "📥 Download Report",
            analysis_text,
            file_name="resume_analysis.txt",
            mime="text/plain",
            use_container_width=True
        )

        if os.path.exists(temp_pdf_path):
            os.remove(temp_pdf_path)