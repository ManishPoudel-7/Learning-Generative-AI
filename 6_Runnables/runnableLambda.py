from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain.schema.runnable import RunnableSequence , RunnableParallel , RunnablePassthrough , RunnableLambda
import os

load_dotenv()
groqKey = os.getenv('GROQ_API_KEY')

model = ChatGroq(
    api_key= groqKey,
    model_name = "llama3-8b-8192"
)
parser =  StrOutputParser()

prompt = PromptTemplate(
    template= "Write me a clever, realy dark and disturbing humor joke about {topic} that has double meaning or wordplay. Make it witty and layered, and  really offensive. Respond with only the joke - no explanations, no extra text, just the punchline.",
    input_variables=['topic']
)

jokeGenerator = RunnableSequence(prompt , model , parser)

parallelChain = RunnableParallel({
    'joke': RunnablePassthrough(),
    'count' : RunnableLambda(lambda x : len(x.split()))
})

finalChain = RunnableSequence(jokeGenerator , parallelChain)
result = finalChain.invoke({'topic':'Intern'})
print(result)