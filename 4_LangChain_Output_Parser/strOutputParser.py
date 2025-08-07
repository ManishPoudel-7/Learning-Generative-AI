from langchain_groq import ChatGroq
from langchain_huggingface import ChatHuggingFace , HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
import os

load_dotenv()

hfKey = os.getenv('HUGGINGFACEHUB_ACCESS_TOKEN')
groqKey = os.getenv('GROQ_API_KEY')

# model = ChatGroq(
#     api_key= groqKey,
#     model_name =  "llama3-8b-8192"
# )

llm = HuggingFaceEndpoint(
    repo_id = "google/gemma-2-2b-it",
    task = 'text-generation'
)

model = ChatHuggingFace(llm = llm)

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


prompt1 = template1.invoke({'topic' : 'black hole'})
result = model.invoke(prompt1)

prompt2 = template2.invoke({'text' : result.content})
res = model.invoke(prompt2)

print(res.content)