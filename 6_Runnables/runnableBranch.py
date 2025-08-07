from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain.schema.runnable import RunnableSequence , RunnableParallel , RunnablePassthrough , RunnableLambda , RunnableBranch
import os

load_dotenv()
groqKey = os.getenv('GROQ_API_KEY')

model = ChatGroq(
    api_key= groqKey,
    model_name = "llama3-8b-8192"
)
parser =  StrOutputParser()

prompt1 =  PromptTemplate(
    template = 'Generate a detailed report on the given {topic}',
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template='Summarize the received {report}',
    input_variables=['report']
)

reportGenerator = RunnableSequence(prompt1 , model , parser)

branchChain = RunnableBranch(
    #(runnable , condition)
    (lambda x: len(x.split())>100 , RunnableSequence(prompt2 , model , parser)),
    RunnablePassthrough()       #default / else condtion
)

finalChain = RunnableSequence(reportGenerator , branchChain)

result = finalChain.invoke({'topic':'Trumps tariff on India'})

print(result)