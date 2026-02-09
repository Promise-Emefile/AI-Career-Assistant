import streamlit as st
from agent import chat_with_agent

st.title("🤖 Promise AI Career Assistant")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

# User input
user_input = st.chat_input("Ask me about Promise...")

if user_input:
    # Add user message to chat and session history
    st.session_state.messages.append({"role": "user", "content": user_input})
    st.chat_message("user").write(user_input)

    # Create a placeholder for assistant reply
    placeholder = st.chat_message("assistant")
    placeholder.write("🤔 Thinking...")  # shows thinking immediately

    # Generate reply
    reply = chat_with_agent(user_input)

    # Update placeholder with actual reply
    placeholder.write(reply)  # replaces "Thinking..."
    
    # Add to session state **once**
    st.session_state.messages.append({"role": "assistant", "content": reply})
