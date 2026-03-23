import streamlit as st
import requests

st.set_page_config(page_title="AI Summarizer", layout="centered")
st.title("🧠 AI Summarizer")
st.caption("Enter text to get a clear and concise summary!")

input_text = st.text_area("Enter your text here:" , height=300)

if st.button("Summarize"):
    if input_text.strip() == "":
        st.warning("Please enter some text to summarize.")
    else:
        with st.spinner("Summarizing..."):
            try:
                response = requests.post(
                    "http://127.0.0.1:8000/summarize",
                    json = {"text": input_text}
                )
                data = response.json()
                st.subheader("Summary:")
                st.write(data["summary"])
            
            except Exception as e:
                st.error(f"an error occured : {e}")

