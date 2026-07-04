import os
import time
import requests
import streamlit as st

# --------------------------------------------------------------------------
# Config
# --------------------------------------------------------------------------
DEFAULT_BACKEND_URL = os.environ.get("BACKEND_URL", "http://localhost:8000")

AGENT_STEPS = ["Planner", "Retriever", "Search", "Generator", "Reviewer"]

STATUS_ICON = {
    "pending": "⏳",
    "running": "🔄",
    "done": "✅",
    "error": "❌",
}

st.set_page_config(page_title="AgentFlow AI", page_icon="🤖", layout="centered")

# --------------------------------------------------------------------------
# Session state
# --------------------------------------------------------------------------
if "agent_status" not in st.session_state:
    st.session_state.agent_status = {step: "pending" for step in AGENT_STEPS}
if "report" not in st.session_state:
    st.session_state.report = ""
if "uploaded_doc_id" not in st.session_state:
    st.session_state.uploaded_doc_id = None
if "history" not in st.session_state:
    st.session_state.history = []


def reset_progress():
    st.session_state.agent_status = {step: "pending" for step in AGENT_STEPS}


# --------------------------------------------------------------------------
# API helpers
# --------------------------------------------------------------------------
def api_upload(base_url: str, file) -> dict:
    files = {"file": (file.name, file.getvalue(), "application/pdf")}
    resp = requests.post(f"{base_url}/upload", files=files, timeout=60)
    resp.raise_for_status()
    return resp.json()


def api_chat(base_url: str, question: str, doc_id: str | None) -> dict:
    payload = {"question": question}
    if doc_id:
        payload["doc_id"] = doc_id
    resp = requests.post(f"{base_url}/chat", json=payload, timeout=120)
    resp.raise_for_status()
    return resp.json()


def api_history(base_url: str) -> list:
    resp = requests.get(f"{base_url}/history", timeout=30)
    resp.raise_for_status()
    return resp.json()


def api_clear_vector_db(base_url: str) -> dict:
    resp = requests.delete(f"{base_url}/vector-db", timeout=30)
    resp.raise_for_status()
    return resp.json()


# --------------------------------------------------------------------------
# Sidebar - connection settings + admin actions
# --------------------------------------------------------------------------
with st.sidebar:
    st.header("⚙️ Settings")
    base_url = st.text_input("Backend URL", value=DEFAULT_BACKEND_URL)

    st.divider()
    st.subheader("📜 History")
    if st.button("Refresh History"):
        try:
            st.session_state.history = api_history(base_url)
        except Exception as e:
            st.error(f"Could not fetch history: {e}")

    for item in st.session_state.history[-10:][::-1]:
        st.caption(item.get("question", str(item)))

    st.divider()
    st.subheader("🗑️ Vector DB")
    if st.button("Clear Vector DB", type="secondary"):
        try:
            api_clear_vector_db(base_url)
            st.success("Vector DB cleared.")
        except Exception as e:
            st.error(f"Failed to clear vector DB: {e}")

# --------------------------------------------------------------------------
# Main UI
# --------------------------------------------------------------------------
st.title("🤖 AgentFlow AI")

st.subheader("Upload PDF")
uploaded_file = st.file_uploader("Choose a PDF file", type=["pdf"], label_visibility="collapsed")

if uploaded_file is not None and st.session_state.uploaded_doc_id is None:
    with st.spinner("Uploading document..."):
        try:
            result = api_upload(base_url, uploaded_file)
            st.session_state.uploaded_doc_id = result.get("doc_id", uploaded_file.name)
            st.success(f"Uploaded: {uploaded_file.name}")
        except Exception as e:
            st.error(f"Upload failed: {e}")

st.subheader("Ask Question")
question = st.text_input("Your question", label_visibility="collapsed", placeholder="Ask something about the document...")

analyze_clicked = st.button("Analyze", type="primary", use_container_width=True)

st.subheader("Agent Progress")
progress_placeholder = st.empty()


def render_progress():
    with progress_placeholder.container():
        for step in AGENT_STEPS:
            status = st.session_state.agent_status[step]
            icon = STATUS_ICON[status]
            cols = st.columns([3, 1])
            cols[0].markdown(f"**{step}**")
            cols[1].markdown(f"<div style='text-align:right'>{icon}</div>", unsafe_allow_html=True)


render_progress()

st.subheader("Report")
report_placeholder = st.empty()
report_placeholder.markdown(st.session_state.report or "_No report yet. Run Analyze to generate one._")

# --------------------------------------------------------------------------
# Analyze flow
# --------------------------------------------------------------------------
if analyze_clicked:
    if not question.strip():
        st.warning("Please enter a question before analyzing.")
    else:
        reset_progress()

        # Mark Planner + Retriever running immediately, mirroring the
        # wireframe's staged progress while we wait on the backend call.
        st.session_state.agent_status["Planner"] = "running"
        render_progress()
        time.sleep(0.3)
        st.session_state.agent_status["Planner"] = "done"
        st.session_state.agent_status["Retriever"] = "running"
        render_progress()

        try:
            with st.spinner("Running agent pipeline..."):
                st.session_state.agent_status["Retriever"] = "done"
                st.session_state.agent_status["Search"] = "running"
                render_progress()

                response = api_chat(base_url, question, st.session_state.uploaded_doc_id)

                st.session_state.agent_status["Search"] = "done"
                st.session_state.agent_status["Generator"] = "running"
                render_progress()
                time.sleep(0.2)

                st.session_state.agent_status["Generator"] = "done"
                st.session_state.agent_status["Reviewer"] = "running"
                render_progress()
                time.sleep(0.2)

                st.session_state.agent_status["Reviewer"] = "done"
                render_progress()

            st.session_state.report = response.get("report") or response.get("answer", "")
            report_placeholder.markdown(st.session_state.report)
            st.success("Analysis complete.")

        except Exception as e:
            # Mark whichever step was running as errored
            for step in AGENT_STEPS:
                if st.session_state.agent_status[step] == "running":
                    st.session_state.agent_status[step] = "error"
            render_progress()
            st.error(f"Analysis failed: {e}")

st.subheader("Download Report")
st.download_button(
    label="Download Report",
    data=st.session_state.report or "",
    file_name="agentflow_report.md",
    mime="text/markdown",
    disabled=not bool(st.session_state.report),
    use_container_width=True,
)