import streamlit as st
import google.generativeai as genai
genai.configure(api_key="AIzaSyBAl61qB9xDPYqtkys2NP344eB9OTUgAUo")
model=genai.GenerativeModel("gemini-2.5-flash")
prompt=st.text_input("Enter a question: ")
if st.button("Submit"):
    response=model.generate_content(prompt)
    st.write(response.text)
