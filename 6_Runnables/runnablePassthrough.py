from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain.schema.runnable import RunnableSequence , RunnableParallel , RunnablePassthrough
import os

load_dotenv()
groqKey = os.getenv('GROQ_API_KEY')

model = ChatGroq(
    api_key= groqKey,
    model_name = "llama3-8b-8192"
)
parser =  StrOutputParser()

prompt1 = PromptTemplate(
    template= "Write me a clever, realy dark and disturbing humor joke about {topic} that has double meaning or wordplay. Make it witty and layered, and  really offensive. Respond with only the joke - no explanations, no extra text, just the punchline.",
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template="Explain the joke that you have received and explain that in as short as you can\n {joke} without adding any thing extra the output should only contain the explanation not any thing praising the joke or anything else",
    input_variables=['joke']
)

jokeGen =  RunnableSequence(prompt1 , model , parser)

parallelChain = RunnableParallel({
    'joke': RunnablePassthrough(),
    'explaination' : RunnableSequence(prompt2 , model , parser)
})

finalChain = RunnableSequence(jokeGen , parallelChain)

result = finalChain.invoke({'topic':'Masturbation'})

# print(result)
print("Joke : \n",result['joke'])
print("Explanation: \n" ,result['explaination'])