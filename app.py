from utils.evidence_analysis import analyze_evidence
import streamlit as st
from utils.ai_insights import generate_ai_insight

st.set_page_config(page_title="ACPIA", page_icon="🛡️", layout="wide")

st.title("🛡️ Agentic Child Protection Investigation Assistant")
st.caption("AI-powered investigation support platform for child protection investigations")
st.divider()

# --- Session state init ---
if "uploaded" not in st.session_state:
    st.session_state.uploaded = []
if "results" not in st.session_state:
    st.session_state.results = {
        "risk": None,
        "threats": None,
        "entities": None,
        "timeline": None,
        "summary": None,
    }

# --- Upload ---
st.subheader("📂 Upload Digital Evidence")
uploaded_files = st.file_uploader(
    "Upload one or more evidence files",
    accept_multiple_files=True,
    type=["txt", "pdf", "docx", "png", "jpg", "jpeg", "csv", "mp4"],
)
if uploaded_files:
    st.session_state.uploaded = uploaded_files

    with st.expander(f"📎 {len(uploaded_files)} file(s) received", expanded=True):
        for f in uploaded_files:
            st.write(f"• `{f.name}` — {f.size / 1024:.1f} KB")

    # Analyze uploaded text files
    for file in uploaded_files:

        if file.type == "text/plain":

            text = file.read().decode("utf-8")

            analysis = analyze_evidence(text)
            st.session_state.results["summary"] = generate_ai_insight(text)
            if analysis["timeline"]:
                st.session_state.results["timeline"] = "\n".join(
                f"- {event}" for event in analysis["timeline"]
                )
            else:
                st.session_state.results["timeline"] = "No timeline events detected."
            st.session_state.results["risk"] = f"""
### {analysis["risk"]}

Reasons:

""" + "\n".join(
    f"- {reason}" for reason in analysis["risk_reasons"]
)

            st.session_state.results["entities"] = f"""
- 👤 People: {", ".join(analysis["people"]) if analysis["people"] else "None"}

- 📧 Emails: {", ".join(analysis["emails"]) if analysis["emails"] else "None"}

- 📞 Phone Numbers: {", ".join(analysis["phones"]) if analysis["phones"] else "None"}
"""

            if analysis["threats"]:
                st.session_state.results["threats"] = "\n".join(
                    f"- {t}" for t in analysis["threats"]
                )
            else:
                st.session_state.results["threats"] = "No threat indicators detected."

st.divider()

# --- Helper for panel rendering ---
def panel(title, key, empty_msg):
    st.subheader(title)
    value = st.session_state.results.get(key)
    if value:
        st.markdown(value.replace("\n", "  \n"))
    else:
        st.info(empty_msg)

col1, col2 = st.columns(2)
with col1:
    panel("🔴 Risk Assessment", "risk", "No analysis yet.")
with col2:
    panel("⚠️ Threat Indicators", "threats", "No threat indicators detected.")

st.divider()

col3, col4 = st.columns(2)
with col3:
    panel("👤 Entities", "entities", "No entities extracted.")
with col4:
    panel("📅 Timeline", "timeline", "No timeline generated.")

st.divider()
panel("📄 AI Investigation Insights", "summary", "No insights generated.")

