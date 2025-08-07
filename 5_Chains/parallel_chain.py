from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain.schema.runnable import RunnableParallel
import os

load_dotenv()
groqKey = os.getenv('GROQ_API_KEY')

model1 = ChatGroq(
    api_key= groqKey,
    model_name = "llama3-8b-8192"
)

model2 = ChatGroq(
    api_key= groqKey,
    model_name = "gemma2-9b-it"
)

prompt1 = PromptTemplate(
    template= 'Generate short and simple notes from the following \n {text}',
    input_variables=['text']
)

prompt2 = PromptTemplate(
    template='Generate 5 quiz type questions from the given \n {text}',
    input_variables=['text']
)

prompt3 = PromptTemplate(
    template='Merge both the notes and quiz into a single document \n {notes} and {quiz}',
    input_variables=['quiz','notes']
)

parser = StrOutputParser()

paralle_chain = RunnableParallel({
    'notes' : prompt1 | model1 | parser,
    'quiz' : prompt2 | model2 | parser
})

merge_chain = prompt3 | model2 | parser

finalChain = paralle_chain | merge_chain 

with open('text.txt' , 'r') as file:
    content = file.read()

res = finalChain.invoke({'text':content})
print(res)

finalChain.get_graph().print_ascii()