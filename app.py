
import streamlit as st
import textwrap
import os
from dotenv import load_dotenv

# ==========================================
# ENVIRONMENT
# ==========================================

load_dotenv()
api_key = st.secretes("GROQ_API_KEY")
from langchain_groq import ChatGroq

llm = ChatGroq(
   model="openai/gpt-oss-120b",
    temperature=0,
    api_key=api_key
)

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="NEXORA AI",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=Inter:wght@400;500;600;700&display=swap');

.stApp {
    background-color: #080d1c;
    background-image:
        radial-gradient(ellipse at 10% 15%, #6038b655 0%, transparent 38%),
        radial-gradient(ellipse at 90% 25%, #1766a044 0%, transparent 38%),
        radial-gradient(ellipse at 50% 100%, #6038b633 0%, transparent 45%),
        linear-gradient(rgba(130,140,220,0.04) 1px, transparent 1px),
        linear-gradient(90deg, rgba(130,140,220,0.04) 1px, transparent 1px),
        linear-gradient(135deg, #080d1c, #10172d 55%, #080d1c);

    background-size: auto, auto, auto, 45px 45px, 45px 45px, auto;
    background-attachment: fixed;
    color: #f5f5ff;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1150px;
    padding-top: 2.5rem;
    padding-bottom: 2rem;
}

h1, h2, h3 {
    font-family: 'Space Grotesk', sans-serif !important;
    color: #ffffff !important;
}

p, label {
    font-family: 'Inter', sans-serif;
}

/* HERO SECTION */

.nexora-hero {
    text-align: center;
    padding: 45px 25px;
    background: rgba(20, 28, 55, 0.55);
    border: 1px solid rgba(167,139,250,0.25);
    border-radius: 25px;
    box-shadow: 0 10px 60px rgba(91,65,180,0.2);
    backdrop-filter: blur(14px);
}

.nexora-logo {
    font-size: 48px;
    margin-bottom: 15px;
    filter: drop-shadow(0 0 15px #8b5cf6);
}

.nexora-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 62px;
    font-weight: 700;
    letter-spacing: 6px;
    background: linear-gradient(90deg, #a78bfa, #60a5fa, #c4b5fd);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.nexora-subtitle {
    color: #b9c6e5;
    font-size: 13px;
    letter-spacing: 2px;
    margin-top: 12px;
}

.nexora-description {
    max-width: 760px;
    margin: 25px auto 0;
    color: #b8c2d9;
    font-family: Arial, sans-serif;
    font-size: 14px;
    line-height: 2;
}

/* TEAM MEMBERS */

.team-members {
    margin: 28px auto 0;
    padding-top: 20px;
    border-top: 1px solid rgba(167,139,250,0.25);
    max-width: 600px;
    color: #dce6ff;
    font-family: Arial, sans-serif;
    font-size: 14px;
    line-height: 2.1;
}

.team-title {
    color: #8ddcff;
    font-size: 15px;
    font-weight: bold;
    letter-spacing: 2px;
    margin-bottom: 8px;
}

/* SECTION TITLES */

.section-title {
    color: #c4b5fd;
    font-family: 'Space Grotesk', sans-serif;
    font-size: 23px;
    font-weight: 600;
    margin: 25px 0 15px;
}

/* INPUT */

div[data-testid="stTextInput"] input {
    background: #151e36;
    color: white;
    border: 1px solid #414b70;
    border-radius: 12px;
    padding: 15px;
}

div[data-testid="stTextInput"] input:focus {
    border-color: #9b8cff;
    box-shadow: 0 0 12px #8065ff44;
}

/* BUTTON */

div.stButton > button {
    width: 100%;
    border: 1px solid #9275f5;
    border-radius: 12px;
    height: 48px;
    color: white;
    font-weight: 600;
    background: linear-gradient(100deg, #7655e8, #3988df);
    transition: 0.3s;
}

div.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 5px 22px #7655e866;
    color: white;
}

/* METRIC CARDS */

div[data-testid="stMetric"] {
    background: rgba(24,34,58,0.85);
    border: 1px solid #303c5d;
    padding: 22px;
    border-radius: 16px;
    box-shadow: 0 5px 20px #00000022;
}

div[data-testid="stMetricLabel"] {
    color: #a8b3ce;
}

div[data-testid="stMetricValue"] {
    color: #bbaaff;
    font-family: 'Space Grotesk', sans-serif;
}

/* SIDEBAR */

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #111a32, #0b1020);
    border-right: 1px solid #303c5d;
}

section[data-testid="stSidebar"] p {
    color: #c2cbe0;
}

/* FOOTER */

.footer {
    text-align: center;
    color: #7886a5;
    font-size: 12px;
    margin-top: 65px;
    padding: 25px;
    border-top: 1px solid #293450;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("## 🧬 NEXORA AI")
    st.caption("RESEARCH INTELLIGENCE PLATFORM")

    st.divider()

    st.markdown("### Navigation")
    st.markdown("🏠 Home")
    st.markdown("🔬 Research Workspace")
    st.markdown("🤖 AI Agents")
    st.markdown("📚 Research History")
    st.markdown("📊 Analytics")

    st.divider()

    st.markdown("### System Status")
    st.success("Interface Online")
    st.info("Agents: Under Development")
    st.info("MCP Servers: Under Development")


# ==========================================
# HERO SECTION
# ==========================================

st.html("""
<div class="nexora-hero">

    <div class="nexora-logo">✧ 🧬 ✧</div>

    <div class="nexora-title">NEXORA AI</div>

    <div class="nexora-subtitle">
        INTELLIGENT MULTI-AGENT RESEARCH ASSISTANT
    </div>

    <div class="nexora-description">
        NEXORA combines the ideas of "Next" and "Aura",
        representing the next generation of intelligent research.
        It reflects our vision of multiple AI agents working together
        to discover knowledge, analyze information, and transform
        complex data into meaningful insights.
    </div>

    <div class="team-members">

        <div class="team-title">PROJECT TEAM</div>

        <div>Farah Omar &nbsp; | &nbsp; 202310385</div>
        <div>Sara Abuaisheh &nbsp; | &nbsp; 202310837</div>
        <div>Doha Alnaimat &nbsp; | &nbsp; 202310679</div>

    </div>

</div>
""")

st.markdown("---")


# ==========================================
# RESEARCH INPUT
# ==========================================

st.markdown(
    '<div class="section-title">✦ Start Your Research</div>',
    unsafe_allow_html=True
)

topic = st.text_input(
    "Research Topic",
    placeholder="e.g. Artificial Intelligence in Healthcare"
)

if st.button("✦  Start Research"):

    if topic.strip():

        st.success(f"Research topic received: {topic}")

        st.info(
            "Your research workspace is ready. "
            "AI agents will be connected in the next development stage."
        )

    else:

        st.warning("Please enter a research topic.")


# ==========================================
# SYSTEM OVERVIEW
# ==========================================

st.markdown(
    '<div class="section-title">✦ System Overview</div>',
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("AI Agents", "0 / 8")

with col2:
    st.metric("Research Reports", "0 / 5")

with col3:
    st.metric("MCP Servers", "0 / 2")


# ==========================================
# FOOTER
# ==========================================

footer_html = """
<div class="footer">
    NEXORA AI · Powered by Intelligent Multi-Agent Systems
    <br><br>
    PHASE 02 · RESEARCH INTELLIGENCE
    <br><br>
    Transforming Research Through Intelligent Collaboration
</div>
"""

st.markdown(
    textwrap.dedent(footer_html),
    unsafe_allow_html=True
)
