import os
import streamlit as st
from workflow import run_workflow

st.set_page_config(page_title="University Survival AI", page_icon="🎓", layout="wide")

# Support both local .env and Streamlit Community Cloud secrets.
try:
    if "GROQ_API_KEY" in st.secrets:
        os.environ["GROQ_API_KEY"] = st.secrets["GROQ_API_KEY"]
    if "GROQ_MODEL" in st.secrets:
        os.environ["GROQ_MODEL"] = st.secrets["GROQ_MODEL"]
except (FileNotFoundError, KeyError):
    pass

st.markdown("""
<style>
.block-container {max-width: 1100px; padding-top: 2rem;}
.hero {padding: 1.5rem 1.7rem; border-radius: 18px;
       background: linear-gradient(120deg,#172554,#312e81); color: white; margin-bottom: 1rem;}
.hero h1 {color:white; margin:0;}
.hero p {color:#dbeafe; margin:.35rem 0 0;}
.agent-card {border:1px solid rgba(120,130,150,.28); border-radius:14px;
             padding:1rem; min-height:145px;}
.small-muted {color: #8792a5; font-size:.9rem;}
.stButton>button {border-radius:10px; font-weight:650;}
</style>
<div class="hero">
  <h1>🎓 University Survival AI</h1>
  <p>Your university crisis desk: five AI agents, one survival plan, and just enough academic sarcasm.</p>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.header("⚙️ Control room")
    st.caption("Powered by Streamlit · LangGraph · Groq")
    model = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")
    st.code(model, language=None)
    st.markdown("---")
    st.markdown("**Agent team**")
    st.write("🧑‍🏫 Professor — academic reality check")
    st.write("🕵️ Excuse Detective — tests the excuse")
    st.write("🔥 Roast Agent — friendly roast")
    st.write("💪 Motivation Agent — encouragement")
    st.write("🗺️ Survival Planner — actionable plan")
    st.markdown("---")
    st.caption("Your Groq API key stays on the server. Never commit it to Git.")

st.subheader("Tell us about your university emergency")
st.caption("Deadlines, group projects, exams, presentations, confusing lecturers — bring it on.")

examples = {
    "Assignment due tomorrow": "My assignment is due tomorrow, I haven't started, and my laptop battery is at 2%.",
    "Group project disaster": "My group has five members. Two disappeared, one only sends memes, and I am doing everything.",
    "Exam panic": "My exam is in three days and I have 12 lectures to study. I keep opening YouTube instead.",
    "Presentation nightmare": "I have to present tomorrow. I made 40 slides and I still don't know what the topic means.",
}
choice = st.selectbox("Try an example (optional)", ["Write my own"] + list(examples))
default_text = "" if choice == "Write my own" else examples[choice]

with st.form("survival_form"):
    problem = st.text_area("Describe your situation", value=default_text, height=150,
        placeholder="Example: My research proposal is due in 48 hours and my methodology is still a mystery...")
    col1, col2 = st.columns(2)
    with col1:
        urgency = st.select_slider("How urgent is it?", options=["Chill", "A bit worried", "Very urgent", "Academic emergency"], value="Very urgent")
    with col2:
        tone = st.selectbox("Roast level", ["Gentle", "Medium", "Extra crispy"], index=1)
    submitted = st.form_submit_button("🚨 Activate survival team", type="primary", use_container_width=True)

if submitted:
    if not problem.strip():
        st.warning("Tell the team what happened first. They are dramatic, not psychic.")
    elif not os.getenv("GROQ_API_KEY"):
        st.error("GROQ_API_KEY is missing. Add it to your .env file or Streamlit Cloud → App settings → Secrets.")
    else:
        with st.spinner("The agents are holding an emergency committee meeting..."):
            try:
                result = run_workflow(problem.strip(), urgency=urgency, roast_level=tone)
            except Exception as exc:
                st.error(f"The workflow hit a problem: {exc}")
                st.info("Check your Groq API key, model name, internet connection and API quota.")
            else:
                if result["scope"] != "University":
                    st.warning(result["response"])
                else:
                    st.success("Emergency committee meeting complete.")
                    st.markdown("### 📋 Your survival report")
                    m1, m2, m3 = st.columns(3)
                    m1.metric("Urgency", result["urgency"])
                    m2.metric("Situation", result["category"])
                    m3.metric("Agents", "5")
                    st.markdown(result["response"])
                    st.markdown("---")
                    st.subheader("🔍 Agent notes")
                    tabs = st.tabs(["🧑‍🏫 Professor", "🕵️ Detective", "🔥 Roast", "💪 Motivation"])
                    keys = ["professor", "detective", "roast", "motivation"]
                    for tab, key in zip(tabs, keys):
                        with tab:
                            st.write(result[key])
                    with st.expander("LangGraph workflow state (developer view)"):
                        st.json({k: v for k, v in result.items() if k != "response"})

st.markdown("---")
st.caption("Use the roast as entertainment, not as a substitute for real academic support. The planner prioritizes practical, honest next steps.")
