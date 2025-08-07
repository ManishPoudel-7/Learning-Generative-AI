from langchain_community.document_loaders import WebBaseLoader   #type: ignore
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

import os

load_dotenv()
groqKey = os.getenv('GROQ_API_KEY')

model = ChatGroq(
    api_key= groqKey,
    model_name = "llama3-8b-8192"
)
parser =  StrOutputParser()

prompt =  PromptTemplate(
    template = "Answer the following question \n {question} from the following text -\n{text} ",
    input_variables=['text' , 'question']
)

url = 'https://www.flipkart.com/'

loader = WebBaseLoader(url)

docs = loader.load()

chain = prompt | model | parser 

result = chain.invoke({'question':'What is the price of this product and what is the cheapest project?' , 'text':docs[0].page_content})

print(result)