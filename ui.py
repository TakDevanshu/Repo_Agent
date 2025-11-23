import streamlit as st
from agent import answer_question

st.set_page_config(page_title="RAG Code Assistant", page_icon="💻", layout="wide")

st.title("💻 RAG Code QA Assistant")
st.write("Ask anything about the ingested codebase. Answers are based strictly on retrieval context.")

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Show past messages
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.chat_message("user").write(msg["content"])
    else:
        st.chat_message("assistant").write(msg["content"])

# User input
input_question = st.chat_input("Ask a question about your code...")

if input_question:
    # Display user message immediately
    st.chat_message("user").write(input_question)
    st.session_state.messages.append({"role": "user", "content": input_question})

    # Call your RAG + LLM
    answer = answer_question(input_question)

    # Display answer
    st.chat_message("assistant").write(answer)
    st.session_state.messages.append({"role": "assistant", "content": answer})
