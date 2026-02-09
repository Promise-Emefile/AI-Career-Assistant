import streamlit as st
from agent import chat_with_agent  # import your function

st.title("🤖 Promise AI Career Assistant")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

# Get user input
user_input = st.chat_input("Ask me about Promise...")

if user_input:
    # Add user message to chat
    st.session_state.messages.append({"role": "user", "content": user_input})
    st.chat_message("user").write(user_input)

    # Create a placeholder for assistant reply
    placeholder = st.empty()
    placeholder.chat_message("assistant").write("🤔 Thinking...")

    # Call agent function directly
    reply = chat_with_agent(user_input)

    # Replace the placeholder with the actual reply
    placeholder.empty()  # remove the "Thinking..." message
    st.chat_message("assistant").write(reply)

    # Add assistant reply to chat
    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.chat_message("assistant").write(reply)