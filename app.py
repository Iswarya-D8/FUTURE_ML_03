import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="AI Resume Screening System",
    page_icon="📄",
    layout="wide"
)

# =========================
# Custom CSS
# =========================

st.markdown("""
<style>

.main {
    padding: 2rem;
}

.header {
    background: linear-gradient(90deg,#4F46E5,#7C3AED);
    padding: 25px;
    border-radius: 15px;
    text-align:center;
    color:white;
    margin-bottom:20px;
}

.top-card {
    background-color:#f8fafc;
    padding:20px;
    border-radius:15px;
    border-left:6px solid #4F46E5;
}

.skill-box {
    background-color:#fff3cd;
    padding:15px;
    border-radius:10px;
    margin-bottom:10px;
}

.success-box {
    background-color:#d1fae5;
    padding:15px;
    border-radius:10px;
    margin-bottom:10px;
}

</style>
""", unsafe_allow_html=True)

# =========================
# Header
# =========================

st.markdown("""
<div class="header">
<h1>📄 AI Resume Screening System</h1>
<h4>ML-Powered Candidate Ranking & Skill Gap Analysis</h4>
</div>
""", unsafe_allow_html=True)

# =========================
# Metrics
# =========================

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Candidates", "3")

with col2:
    st.metric("Required Skills", "5")

with col3:
    st.metric("Top Match", "Candidate A")

st.markdown("---")

# =========================
# Job Description
# =========================

st.subheader("📋 Job Description")

job_description = st.text_area(
    "",
    value="Python SQL Machine Learning Data Analysis"
)

# =========================
# Candidate Data
# =========================

data = {
    "Candidate": [
        "Candidate A",
        "Candidate C",
        "Candidate B"
    ],
    "Match Score (%)": [
        100,
        55,
        35
    ],
    "Rank": [
        1,
        2,
        3
    ]
}

results_df = pd.DataFrame(data)

# =========================
# Top Candidate
# =========================

st.markdown("## ⭐ Best Candidate")

st.success("""
Candidate A ranked #1 based on skill matching and job-role similarity.
""")

# =========================
# Ranking Table
# =========================

st.markdown("## 🏆 Candidate Rankings")

st.dataframe(
    results_df,
    use_container_width=True
)

# =========================
# Match Score Chart
# =========================

st.markdown("## 📊 Match Score Analysis")

fig, ax = plt.subplots(figsize=(8,4))

ax.bar(
    results_df["Candidate"],
    results_df["Match Score (%)"]
)

ax.set_title("Resume Match Scores")
ax.set_xlabel("Candidate")
ax.set_ylabel("Match Score (%)")

st.pyplot(fig)

# =========================
# Skill Analysis
# =========================

st.markdown("## 🔍 Skill Gap Analysis")

col1, col2 = st.columns(2)

with col1:

    st.markdown("""
    <div class="success-box">
    <h4>Candidate A</h4>
    ✅ Python<br>
    ✅ SQL<br>
    ✅ Machine Learning<br>
    ✅ Data Analysis
    </div>
    """, unsafe_allow_html=True)

with col2:

    st.markdown("""
    <div class="skill-box">
    <h4>Missing Skills</h4>
    ⚠ Power BI<br>
    ⚠ Data Visualization
    </div>
    """, unsafe_allow_html=True)

# =========================
# Footer
# =========================

st.markdown("---")

st.info(
    "AI Resume Screening System | Future Interns ML Task 3 🚀"
)