import streamlit as st
from pathlib import Path
from store import build_index
from answer import ask

st.title("Chat with your documents")

uploaded = st.file_uploader("Upload a PDF", type = "pdf")

if uploaded:
    Path("docs").mkdir(exist_ok=True)
    path = Path("docs") / uploaded.name
    if st.session_state.get("indexed") != uploaded.name:
        path.write_bytes(uploaded.getbuffer())
        with st.spinner("Reading and indexing your document..."):
            build_index(str(path))
        st.session_state["indexed"] = uploaded.name
    st.success(f"Ready: {uploaded.name}")
question = st.text_input("Ask a question about your documents")

if question:
    with st.spinner("Thinking..."):
        answer, sources = ask(question)
    st.write(answer)
    with st.expander("Sources"):
        for text, meta in sources:
            st.markdown(f"**{meta['source']}, page {meta["page"]}**")
            st.write(text)