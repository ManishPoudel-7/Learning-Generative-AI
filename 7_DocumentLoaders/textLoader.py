from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.document_loaders import TextLoader # type: ignore

import os

load_dotenv()
groqKey = os.getenv('GROQ_API_KEY')

model = ChatGroq(
    api_key= groqKey,
    model_name = "llama3-8b-8192"
)
parser =  StrOutputParser()

prompt =  PromptTemplate(
    template = "Generate a summary of the received text in such a way it can be understood by even a child \n {text} ",
    input_variables=['text']
)

loader = TextLoader('cricket.txt' , encoding= 'utf-8')

docs = loader.load()

chain = prompt | model | parser

result = chain.invoke({'text':docs[0].page_content})

print(result)