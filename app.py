import streamlit as st
from groq import Groq
st.set_page_config(page_title = "myapp_llm" , layout = "centered")
st.title("AI Interview Assistant")
st.caption("Launched by Pradeep S")
st.caption("This application generates Questions and answers for interviews")
with st.sidebar.expander("ℹ️ Page Info"):
  st.write("AI Interview Assistant")
  st.write("This application generates interview questions and answers using Generative AI.")
with st.sidebar.expander("👤 Profile"):
  st.write("Name: Pradeep S")
  st.write("Course: B.E. AIML")
  st.write("Year: 3rd Year")
  st.write("College: SIET, Tumakuru")
st.sidebar.divider()
st.sidebar.title("Interview Settings")
role = st.sidebar.selectbox("Job role",["Python Developer","ML Developer","Data Analyst","software engineer","DevOps Engineer","Network Engineer"])
difficulty = st.sidebar.selectbox("difficulty",["begineer","intermediate","advanced"])
mymodel = st.sidebar.selectbox("Model", ["openai/gpt-oss-20b","openai/gpt-oss-120b","qwen/qwen3.8-27b"])
nq = st.sidebar.slider("Number of Questions", 1, 10, 1)
key = st.secrets['GROQ_API_KEY']
prompt = "give " + str(nq) + " frequently asked interview questions with answers for the job role " + role + " with " + difficulty + " difficulty level"
client = Groq(api_key = key)
if st.sidebar.button("Generate"):
  response = client.chat.completions.create(
    model = mymodel,
    messages = [
      {
        "role" : "system",
        "content" : "you are an expert and experienced technical interviewer"
      },
      {
        "role" : "user",
        "content" : prompt
      } ],
    temperature = 0.3
  )
  st.write(response.choices[0].message.content)
  st.caption("powered by github and streamlit")
