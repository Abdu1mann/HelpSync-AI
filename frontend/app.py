import os
import requests
import streamlit as st

API = os.environ.get("API_URL", "http://127.0.0.1:8000")
st.title("HelpSync AI")
st.session_state.setdefault("chat", [])

question = st.chat_input("Describe your problem")
if question:
    result = requests.post(API + "/chat", json={"message": question}, timeout=120).json()
    st.session_state.chat += [("user", question), ("assistant", result["reply"])]

for role, text in st.session_state.chat:
    st.chat_message(role).write(text)

st.sidebar.header("Tickets")
for t in requests.get(API + "/tickets", timeout=30).json():
    number = str(t["id"])
    st.sidebar.write("#" + number + " " + t["message"] + " (" + t["status"] + ")")
    if t["status"] == "open" and st.sidebar.button("Close #" + number):
        requests.post(API + "/tickets/" + number + "/close", timeout=30)
        st.rerun()

