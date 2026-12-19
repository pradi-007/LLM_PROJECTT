import streamlit as st
from groq import Groq

st.set_page_config(page_title = "myapp_llm" , layout = "centered")
st.title("AI Interview Assistant")
st.caption("Launched by Pradeep S")
st.caption("This application generates Questions and answers for interviews")

st.sidebar.title("Navigation")

section = st.sidebar.radio("Select Section",["Page Info","Profile"])

if section == "Page Info":

  st.sidebar.header(" AI Interview Assistant")

  st.sidebar.write("An AI-powered application designed to help students and professionals prepare for technical interviews.")

  st.sidebar.divider()

  st.sidebar.subheader(" Features")

  st.sidebar.markdown("""
  - AI-generated interview questions
  - Detailed answers
  - Multiple job roles
  - Different difficulty levels
  - Multiple AI models
  - Custom number of questions
  """)

  st.sidebar.divider()

  st.sidebar.subheader(" Technologies Used")

  st.sidebar.markdown("""
  - Python
  - Streamlit
  - Groq API
  - Large Language Models
  - GitHub
  - Generative AI
  """)

  st.sidebar.divider()

  st.sidebar.subheader(" How to Use")

  st.sidebar.markdown("""
  1. Select your job role.
  2. Select difficulty level.
  3. Choose an AI model.
  4. Select number of questions.
  5. Click Generate.
  """)

  st.sidebar.info("Developed by Rahul G")
  st.sidebar.caption("Version 1.0 | 2026")

elif section == "Profile":

  st.sidebar.header(" Developer Profile")

  st.sidebar.subheader("Pradeep S")

  st.sidebar.write("Aspiring AI Engineer | Machine Learning Enthusiast | FinTech Developer")

  st.sidebar.divider()

  st.sidebar.subheader(" About Me")

  st.sidebar.write("""
  I am an Artificial Intelligence and Machine Learning engineering student passionate about artificial intelligence, financial technology, algorithmic trading, data science and developing intelligent solutions to real-world problems.
  """)

  st.sidebar.divider()

  st.sidebar.subheader(" Academic Information")

  st.sidebar.write("**Name:** Pradeep S")
  st.sidebar.write("**USN:** 1SV24AI031")
  st.sidebar.write("**CGPA:** 8.5")
  st.sidebar.write("**College:** Shridevi Institute of Engineering and Technology")
  st.sidebar.write("**University:** Visvesvaraya Technological University")
  st.sidebar.write("**Degree:** Bachelor of Engineering")
  st.sidebar.write("**Branch:** Artificial Intelligence and Machine Learning")
  st.sidebar.write("**Year:** 3rd Year")
  st.sidebar.write("**Location:** Karnataka, India")

  st.sidebar.divider()

  st.sidebar.subheader(" Technical Skills")

  with st.sidebar.expander("Programming Languages"):
    st.markdown("""
    - Python
    - C Programming
    - SQL
    - Pine Script
    """)

  with st.sidebar.expander("Artificial Intelligence"):
    st.markdown("""
    - Machine Learning
    - Deep Learning
    - Neural Networks
    - Generative AI
    - Large Language Models
    - Image Classification
    """)

  with st.sidebar.expander("Tools and Technologies"):
    st.markdown("""
    - GitHub
    - Google Colab
    - Streamlit
    - VS Code
    - Pandas
    - NumPy
    - Scikit-learn
    - Matplotlib
    - Seaborn
    - Groq API
    """)

  with st.sidebar.expander("Financial Technologies"):
    st.markdown("""
    - Algorithmic Trading
    - Strategy Backtesting
    - Technical Analysis
    - Risk Management
    - TradingView
    - Market Data Analysis
    """)

  st.sidebar.divider()

  st.sidebar.subheader(" Major Projects")

  with st.sidebar.expander("Quant Edge"):
    st.write("AI-powered algorithmic trading and strategy backtesting platform for cryptocurrency market analysis, strategy optimization and risk evaluation.")

  with st.sidebar.expander("RIO AI"):
    st.write("A financial market analytics project focused on intelligent trading tools and market visualization.")

  with st.sidebar.expander("AI Interview Assistant"):
    st.write("A Generative AI application that generates customized interview questions and answers using Groq API and Streamlit.")

  with st.sidebar.expander("AquaRoute"):
    st.write("An urban flood intelligence project focused on flood nowcasting and emergency response.")

  with st.sidebar.expander("Brain Tumor Classification"):
    st.write("A deep learning project for classifying brain MRI images.")

  with st.sidebar.expander("Car Price Prediction"):
    st.write("A machine learning project involving data preprocessing and vehicle price prediction.")

  with st.sidebar.expander("Diabetes Prediction"):
    st.write("A machine learning classification project using the Random Forest algorithm.")

  st.sidebar.divider()

  st.sidebar.subheader(" Research Interests")

  st.sidebar.markdown("""
  - Artificial Intelligence
  - Machine Learning
  - Generative AI
  - Financial Technology
  - Algorithmic Trading
  - Quantitative Finance
  - Predictive Analytics
  - Autonomous AI Agents
  - Deep Learning
  - Data Science
  """)

  st.sidebar.divider()

  st.sidebar.subheader(" Activities and Achievements")

  st.sidebar.markdown("""
  - Bengaluru Tech Summit 2026 presentation
  - Smart India Hackathon project preparation
  - Cloud Computing coursework
  - Machine Learning projects
  - AI application development
  - Algorithmic trading research
  """)

  st.sidebar.divider()

  st.sidebar.subheader(" Personal Strengths")

  st.sidebar.markdown("""
  - Problem-solving
  - Analytical thinking
  - Research-oriented mindset
  - Innovation and creativity
  - Continuous learning
  - Team collaboration
  - Entrepreneurial mindset
  - Adaptability
  """)

  st.sidebar.divider()

  st.sidebar.subheader(" Career Objectives")

  st.sidebar.write("""
  To become an AI Engineer and Quantitative Developer specializing in Artificial Intelligence, Machine Learning, Generative AI and Financial Technology.
  """)

  st.sidebar.write("""
  To pursue higher education in Artificial Intelligence and develop intelligent applications that solve real-world problems.
  """)

  st.sidebar.info("My Vision: To build innovative, intelligent and scalable AI technologies that transform finance and everyday life.")

  st.sidebar.caption("Pradeep S © 2026")


st.subheader("Interview Settings")

role = st.selectbox("Job role",["Python Developer","ML Developer","Data Analyst","software engineer","DevOps Engineer","Network Engineer"])
difficulty = st.selectbox("difficulty",["begineer","intermediate","advanced"])
mymodel = st.selectbox("Model", ["openai/gpt-oss-20b","openai/gpt-oss-120b","qwen/qwen3.8-27b"])
nq = st.slider("Number of Questions", 1, 10, 1)
key = st.secrets['GROQ_API_KEY']
prompt = "give " + str(nq) + " frequently asked interview questions with answers for the job role " + role + " with " + difficulty + " difficulty level"
client = Groq(api_key = key)
if st.button("Generate"):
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
