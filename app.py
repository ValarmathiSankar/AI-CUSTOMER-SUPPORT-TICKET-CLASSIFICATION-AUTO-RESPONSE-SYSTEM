import streamlit as st
from model import predict_category, auto_reply

st.title("🤖 AI Customer Support System")

message = st.text_area("Enter customer message")

if st.button("Analyze"):
    category = predict_category(message)
    reply = auto_reply(category)

    st.write("📂 Category:", category)
    st.write("💬 Suggested Reply:", reply)
