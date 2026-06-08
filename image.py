from PIL import Image
import streamlit as st
import google.generativeai as genai
st.title("AI Image Generator")
a = st.file_uploader("Upload a file",type=["jpg", "jpeg", "png", "pdf"])
genai.configure(api_key="AIzaSyBAl61qB9xDPYqtkys2NP344eB9OTUgAUo")
model=genai.GenerativeModel("gemini-2.5-flash")
prompt=st.text_area("Enter")
if st.button("Submit"):
    c=Image.open(a)
    r=model.generate_content([c,prompt])
    st.write(r.text)