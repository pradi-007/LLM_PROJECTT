import streamlit as st
import groq as Groq

st.set_page_config(page_title = "myapp_llm", layout = "centered")

st.title("AI Interview Assisstant")

st.caption("Launched by Pradeep s")

st.caption("This appliaction gives you question")

role = st.selectbox("JOb role", ["Python Developer", "ML Developer", "Data Analyst", "Software Engineering", "Devops Engineer", "Network Engineer"])

role = st.selectbox("Difficulty level", ["Beginner", "Intermediate", "Advanced"])

difficulty = st.selectbox("Difficulty level", ["Beginner", "Intermediate", "Advanced"])

model = st.selectbox("Model, "qwen/qwen3.8-27b", "openai/gpt-oss-20b", "openai/gpt-oss-120b"])

key = st.secrets['GROQ_API_KEY']
