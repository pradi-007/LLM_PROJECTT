import streamlit as st
from groq import Groq

st.set_page_config(page_title = "myapp_llm", layout = "centered")

st.title("AI Interview Assisstant")

st.caption("Launched by Pradeep s")

st.caption("This appliaction gives you question")

role = st.selectbox("JOb role", ["Python Developer", "ML Developer", "Data Analyst", "Software Engineering", "Devops Engineer", "Network Engineer"])

role = st.selectbox("Difficulty level", ["Beginner", "Intermediate", "Advanced"])

difficulty = st.selectbox("Difficulty level", ["Beginner", "Intermediate", "Advanced"])

mymodel = st.selectbox("model", ["openai/gpt-oss-120b","openai/gpt-oss-20b","qwen/qwen3.8-27b"])

key = st.secrets['GROQ_API_KEY']

prompt = "Give 5 Frequently asked Interview Question with Answers for the job role" + role + "with" + difficulty + "difficulty level"

client = Groq(api_key = key)
