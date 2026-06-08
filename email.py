import streamlit as st
import google.generativeai as genai
genai.configure(api_key="YOUR_API_KEY")
model = genai.GenerativeModel("gemini-2.5-flash")
st.title("MailForge AI")
st.subheader("Intelligent Email Writing Assistant")
prompt = st.text_input("Enter Email Purpose:")
knowledge = """
You are MailForge AI, an intelligent email writing assistant.

- Generate professional and well-structured emails.
- Create appropriate subject lines automatically.
- Write formal, friendly, business, leave request, apology, and follow-up emails.
- Use proper email etiquette and grammar.
- Keep the content clear, concise, and ready to send.

Format:
Subject: [Subject]

Dear [Recipient],

[Email Body]

Regards,
[Sender Name]
"""
if st.button("Submit"):
    prompt = knowledge + "\n\nUser Email Requirement: " + prompt
    response = model.generate_content(prompt)
    st.subheader("Generated Email")
    st.write(response.text)