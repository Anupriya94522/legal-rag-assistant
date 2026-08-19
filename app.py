import streamlit as st
from rag import get_answer

st.set_page_config(
    page_title="Legal RAG Assistant",
    page_icon="⚖️"
)

st.title("⚖️ Legal RAG Assistant")
st.write("Ask questions from your legal documents")

question = st.text_input("Enter your legal question:")

if question:
    with st.spinner("Searching documents..."):
        answer = get_answer(question)

    st.subheader("Answer:")
    st.write(answer)