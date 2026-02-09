import streamlit as st
import time
from agent import chat_with_agent

st.set_page_config(page_title="🤖 Promise AI Career Assistant")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

# User input
user_input = st.chat_input("Ask me about Promise...")

if user_input:
    # Save and display user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    st.chat_message("user").write(user_input)

    # Create assistant placeholder
    placeholder = st.chat_message("assistant")

    # Call agent and simulate streaming
    full_reply = chat_with_agent(user_input)
    
    # Optional: streaming effect
    displayed_text = ""
    for char in full_reply:
        displayed_text += char
        placeholder.write(displayed_text)
        time.sleep(0.01)  # adjust speed, 0.01 sec per char
    
    # Save assistant reply once
    st.session_state.messages.append({"role": "assistant", "content": full_reply})

