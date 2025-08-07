from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import os

load_dotenv()

hfKey = os.getenv('HUGGINGFACEHUB_ACCESS_TOKEN')
groqKey = os.getenv('GROQ_API_KEY')

model = ChatGroq(
    api_key= groqKey,
    model_name =  "llama3-8b-8192"
)

# 1st Detailed Report Prompt
template1 = PromptTemplate(
    template= 'Write a detailed report on {topic}',
    input_variables=['topic']
)

#2nd prompt for Summary
template2 = PromptTemplate(
    template='Write a five line summary on the following text./n {text}',
    input_variables=['text']
)

parser = StrOutputParser()

report_chain = template1 | model | parser
summary_chain = template2 | model | parser

def full_chain(inputs):
    report = report_chain.invoke(inputs)
    summary = summary_chain.invoke({"text": report})
    return summary


result = full_chain({"topic": "Black Hole"})
print(result)