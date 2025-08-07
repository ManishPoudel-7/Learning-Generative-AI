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

prompt1 = PromptTemplate(
    template= 'Generate a detailed report on {topic}',
    input_variables=['topic'] 
)

prompt2 = PromptTemplate(
    template = "Generate a 5 point summary on the given \n {text}",
    input_variables=['text']
)

parser = StrOutputParser()

chain = prompt1 | model | parser | prompt2 | model | parser

result = chain.invoke({'topic':'Corruption in India'})

print(result)

chain.get_graph().print_ascii()