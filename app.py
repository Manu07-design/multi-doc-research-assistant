import streamlit as st
from rag_pipeline import answer_query

st.set_page_config(page_title="AI Research Assistant")

st.title("Multi-Document Research Assistant")

st.write("Ask questions from your uploaded documents.")

query = st.text_input("Enter your question")

if query:
    answer, citations = answer_query(query)

    st.subheader("Answer")
    st.write(answer)

    st.subheader("Citations")
    st.write(citations)