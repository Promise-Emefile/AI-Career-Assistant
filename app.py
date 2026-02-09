import streamlit as st
import requests

st.title("🤖 Promise AI Career Assistant")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

user_input = st.chat_input("Ask me about Promise...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    st.chat_message("user").write(user_input)

    resp = requests.post(
        "http://127.0.0.1:5000/chat",
        json={"message": user_input}
    )

    reply = resp.json()["reply"]

    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.chat_message("assistant").write(reply)