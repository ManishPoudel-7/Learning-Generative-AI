from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate, load_prompt
import streamlit as st # type: ignore
import os

load_dotenv()   
# Model Creation
groq_api_key = os.getenv("GROQ_API_KEY")
model = ChatGroq(
    api_key = groq_api_key,
    model_name = "llama3-8b-8192"
)

#UI
st.header("Research Tool")
paper_input = st.selectbox("Select Paper Name" , ["Attention is all you need" , "Blockchain Security" , "AI and its complications"])
style_input =  st.selectbox("Select Explanation Style",["Beginner-Friendly" , "Formal" , "Technical"])
length_input = st.selectbox("Select Length of Output " , ["Short(1-2 Para)" , "Medium(3-5 Para)" , "Long(6-9 Para)"])

# Template Loading

template = load_prompt('template.json')

# Fill the Placeholders

# prompt = template.invoke({
#     'paper_input':paper_input,
#     'style_input':style_input,
#     'length_input':length_input
#     })

if st.button('Summarize'):
    chain =  template | model
    result = chain.invoke({
    'paper_input':paper_input,
    'style_input':style_input,
    'length_input':length_input
    })

    st.write(result.content)