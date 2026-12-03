import streamlit as st
import requests

API_URL = "http://3.27.219.38:8000/generate"

st.set_page_config(page_title="Llama 3.2 Chatbot", page_icon="🤖")
st.title("🤖 Self-Hosted Llama 3.2 (AWS EC2)")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Ask Llama 3.2 anything..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Generating response..."):
            try:
                res = requests.post(API_URL, json={"prompt": prompt}, timeout=60)
                res.raise_for_status()
                reply = res.json()["response"]
            except Exception as e:
                reply = f"Connection error: {e}"
            st.markdown(reply)

    st.session_state.messages.append({"role": "assistant", "content": reply})