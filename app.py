
import streamlit as st
from chatbot import ask_chatbot
from policy_loader import load_policies

st.set_page_config(
    page_title="NovaTech Policy Assistant",
    page_icon="📘",
    layout="centered"
)

st.title("📘 NovaTech Solutions")
st.subheader("Company Policy Assistant")

st.write(
    "Ask questions about company leave, attendance, "
    "remote work, reimbursement, and security policies."
)

st.info(
    "This is a demonstration chatbot using fictional "
    "NovaTech Solutions policies."
)

# Load policies
try:
    policies = load_policies()
    st.caption(f"📂 {len(policies)} policy documents loaded")
except Exception as error:
    st.error(f"Could not load policy documents: {error}")
    st.stop()

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Clear conversation
if st.button("Clear conversation"):
    st.session_state.messages = []
    st.rerun()

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# User input
question = st.chat_input("Ask a company policy question...")

if question:
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.write(question)

    answer = ask_chatbot(question)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

    with st.chat_message("assistant"):
        st.write(answer)

# Sidebar
with st.sidebar:
    st.header("Available Policies")

    for policy_name in policies:
        st.write("📄 " + policy_name.replace("_", " ").title())

    st.divider()

    st.caption("NovaTech Solutions — Fictional Demo")
    st.caption("No external API or real company data is used.")
