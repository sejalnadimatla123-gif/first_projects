import google.generativeai as genai
import streamlit as st
import os
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-2.5-flash")

st.set_page_config(page_title="AI Resume Improver",layout="centered")
st.title("💼 AI Resume Improver")
st.caption("Upload your resume and let AI enhance it for you!")
job_descp = st.text_area("paste your job description here (optional)", height=150)
resume_text = st.text_area("paste your resume here", height = 300)

if st.button("✨ Improve Resume"):
    if resume_text.strip() == "":
        st.warning("Please paste your text in the text above.")
    
    else:
        with st.spinner("Improving your resume..."):
            try:
                if job_descp.strip():
                    prompt = f"""
                    Improve the following resume to match this job description:
                    - Make it professional
                    - Use strong action words
                    - Fix grammar
                    - Make it ATS-friendly
                    - Tailor it to the job description below

                    job description : {job_descp}
                    
                    resume : {resume_text}
                    """

                else:
                    prompt = f"""
                    Improve the following resume:
                    - Make it professional
                    - Use strong action words
                    - Fix grammar
                    - Make it ATS-friendly

                    resume : {resume_text}
                    """
                response = model.generate_content(prompt)
                improved_resume = response.text

                st.subheader("Resume comaprison 📄")
                col1 , col2 = st.columns(2)

                with col1:
                    st.markdown("**Original Resume**")
                    st.text_area("",value=resume_text, height=400,disabled=True)
            
                with col2:
                    st.markdown("**Improved Resume**")
                    st.text_area("",value=improved_resume, height=400 , disabled=True)
            
                st.download_button(
                label="Download improved resume",
                data=improved_resume,
                file_name="improved_resume.txt",
                mime="text/plain"
            )
            
            except Exception as e:
                st.error(f"an error occured : {str(e)}")
                
         

            
            