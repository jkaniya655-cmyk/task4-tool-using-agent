from pathlib import Path

import streamlit as st

from agent import run_agent
from document_tools import DOCS_FOLDER, list_documents

st.set_page_config(page_title="AI Agent - Task 4", page_icon="🤖")

st.title("🤖 Tool-Using AI Agent")
st.write(
    "Type an instruction. The agent will choose tools, run them step by step, "
    "and show you everything it did."
)

# ---------- Sidebar: documents and tools ----------
with st.sidebar:
    st.header("📄 Documents")
    uploaded = st.file_uploader("Add a PDF or TXT file", type=["pdf", "txt"])
    if uploaded is not None:
        DOCS_FOLDER.mkdir(exist_ok=True)
        save_name = Path(uploaded.name).name
        (DOCS_FOLDER / save_name).write_bytes(uploaded.getvalue())
        st.success(f"Saved {save_name}")

    files = list_documents().get("files", [])
    st.write("Files the agent can use:")
    for name in files:
        st.write(f"- {name}")

    st.header("🛠️ Tools")
    st.write(
        "- calculator\n"
        "- get_current_datetime\n"
        "- days_between_dates\n"
        "- list_documents\n"
        "- read_document_text\n"
        "- summarize_document\n"
        "- extract_details"
    )

# ---------- Example instructions ----------
examples = [
    "How many days are left from today until 2026-12-19, and how many hours is that?",
    "List the documents, then summarize sample.txt.",
    "Extract the important details from sample.txt and count how many dates it mentions.",
    "What is (250 + 150) / 4 ?",
]

if "request_text" not in st.session_state:
    st.session_state["request_text"] = ""

st.write("Try an example:")
for example in examples:
    if st.button(example, key=example):
        st.session_state["request_text"] = example

# ---------- Input form: pressing Enter submits ----------
with st.form("agent_form"):
    request = st.text_input("Your instruction:", key="request_text")
    run_clicked = st.form_submit_button("Run Agent", type="primary")

# ---------- Run the agent ----------
if run_clicked:
    if not request.strip():
        st.warning("Please type an instruction first.")
    else:
        try:
            with st.spinner("The agent is working..."):
                answer, steps = run_agent(request)

            st.subheader("🔍 What the agent did")
            if not steps:
                st.info("The agent answered directly without using any tool.")
            for s in steps:
                with st.expander(f"Step {s['step']}: {s['tool']}", expanded=False):
                    st.write("**Inputs:**")
                    st.json(s["inputs"])
                    st.write("**Output:**")
                    st.json(s["output"])

            st.subheader("✅ Final answer")
            st.write(answer)
        except Exception as error:
            st.error(f"Something went wrong: {error}")