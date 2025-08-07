from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain.schema.runnable import RunnableSequence , RunnableParallel
import os

load_dotenv()
groqKey = os.getenv('GROQ_API_KEY')

model = ChatGroq(
    api_key= groqKey,
    model_name = "llama3-8b-8192"
)
parser =  StrOutputParser()

prompt1 = PromptTemplate(
    template="Generate tweet about the provided {topic} it should only contain 1 tweet without any extra data",
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template='Generate a linkedin post about the received {topic} it should only contain 1 linkedin post without any extra data',
    input_variables=['topic']
)

parallelChain = RunnableParallel({
    'tweet': RunnableSequence(prompt1 , model , parser),
    'linkedIn' :RunnableSequence(prompt2 , model , parser)
})


result = parallelChain.invoke({'topic':'AI'})

# print(result)
print("Tweet :" , result['tweet'])
print("LinkedIn :" , result['linkedIn'])