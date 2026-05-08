import sys
import os

# ---------------------------------------------------------
# Intercept native execution (python streamlit_app.py)
# Must be at the very top to prevent warnings!
# ---------------------------------------------------------
if __name__ == "__main__":
    from streamlit.web import cli as stcli
    from streamlit import runtime
    
    # Only run the CLI if the Streamlit runtime isn't already active
    if not runtime.exists():
        sys.argv = ["streamlit", "run", __file__]
        sys.exit(stcli.main())

# Add the project root to the Python path so Streamlit can find the modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import streamlit as st
import uuid
from search.chain import get_response
from database.chat_memory import save_message, get_chat_history

# Page config
st.set_page_config(page_title="Conversational RAG Chatbot", page_icon="🤖")

st.title("🤖 Conversational RAG Chatbot")
st.caption("Powered by Mistral + MongoDB Atlas")

# Create session ID
if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

session_id = st.session_state.session_id

# Initialize chat history in UI
if "messages" not in st.session_state:
    st.session_state.messages = []

# Load previous chat from MongoDB
if len(st.session_state.messages) == 0:
    history = get_chat_history(session_id)
    for role, content in history:
        st.session_state.messages.append({"role": role, "content": content})

# Display chat messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User input
user_input = st.chat_input("Ask something...")

if user_input:
    print(f"\n{'='*50}\n[UI] New User Question: '{user_input}'\n{'='*50}")
    # Show user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Save to DB
    save_message(session_id, "user", user_input)

    # Generate response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = get_response(user_input, session_id)
            st.markdown(response)

    # Save response
    st.session_state.messages.append({"role": "assistant", "content": response})
    save_message(session_id, "assistant", response)