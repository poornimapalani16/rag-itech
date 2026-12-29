import streamlit as st
from rag import RAG, label

st.title("College Handbook Assistant")
st.caption("Answers come from the documents in data/. Check the sources for important decisions.")


@st.cache_resource(show_spinner="Loading models and building the index...")
def load():
    return RAG()


rag = load()
question = st.text_input("Ask about attendance, exams, hostel, library or fees")
if question.strip():
    with st.spinner("Thinking..."):
        result = rag.ask(question)
    st.subheader("Answer")
    st.write(result["answer"])
    if result["sources"]:
        st.write("**Sources:** " + "; ".join(result["sources"]))
    with st.expander("Retrieved chunks and similarity scores"):
        for doc, score in result["retrieved"]:
            st.markdown(f"**{label(doc)}** (score {score:.2f})")
            st.text(doc.page_content)
