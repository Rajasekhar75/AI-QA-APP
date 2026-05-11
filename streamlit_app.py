import streamlit as st
import requests

# FastAPI endpoint
API_URL = "http://127.0.0.1:8000/ask"

st.set_page_config(page_title="AI Q&A App", layout="centered")

st.title("🤖 AI Q&A Assistant")
st.write("Ask any question and get an AI-powered answer.")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
    st.session_state.chat_history.append(("assistant", "Hello! How can I assist you today?"))

st.sidebar.title("Settings")
st.sidebar.write("Simple AI Q&A App")

if st.sidebar.button("Clear Chat"):
    st.session_state.chat_history = []
    st.session_state.chat_history.append(("assistant", "Hello! How can I assist you today?"))
    

# User input
query = st.chat_input("Ask something...")

if query:
    st.session_state.chat_history.append(("user", query))
    answer = ""

    with st.spinner("Thinking..."):
        try:
            response = requests.post(API_URL, json={"query": query}, timeout=10)
            if response.status_code == 200:
                data = response.json()
                answer = data.get("answer", "")
            else:
                st.error(response.text)
                answer = "Error from API"
        except Exception as e:
            st.error(e)
            answer = "Failed to connect to backend"

    st.session_state.chat_history.append(("assistant", answer))

# Display chat
for role, message in st.session_state.chat_history:
    if role == "user":
        st.chat_message("user").write(message)
    else:
        st.chat_message("assistant").write(message)