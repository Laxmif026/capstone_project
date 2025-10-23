import streamlit as st
import sys
from pathlib import Path

# Add project root to sys.path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from rag_chatbot import answer_question

# Page config
st.set_page_config(page_title="HR Leave Policy Chatbot", layout="wide")
st.title(" HR Leave Policy Chatbot")
st.write("Hello!  I’m your HR assistant. I can help you with company policies like leave, benefits, and working hours.")

# Session state for chat history
if "messages" not in st.session_state:
    st.session_state["messages"] = []
    st.session_state["greeted"] = False

# Initial greeting
if not st.session_state["greeted"]:
    st.session_state["messages"].append({
        "role": "assistant",
        "content": "Hi! I specialize in HR policies. Ask me about leave, benefits, or working hours."
    })
    st.session_state["greeted"] = True

# Display chat history
for msg in st.session_state["messages"]:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User input
if prompt := st.chat_input("Type your question here..."):
    st.session_state["messages"].append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # HR domain keywords
    hr_keywords = ["leave", "vacation", "policy", "benefits", "working hours", "remote work", "maternity", "sick"]

    # Check if question is outside HR domain
    if not any(word in prompt.lower() for word in hr_keywords):
        response = (
            "I only have knowledge about HR policies and leave rules. "
            "Would you like me to answer questions related to that?"
        )
    else:
        with st.chat_message("assistant"):
            with st.spinner("Searching and generating answer..."):
                response = answer_question(prompt)

    st.session_state["messages"].append({"role": "assistant", "content": response})
    st.markdown(response)