from langchain_core.messages import SystemMessage , AIMessage , HumanMessage
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()

groq_api_key =  os.getenv("GROQ_API_KEY")

model = ChatGroq(
    api_key=groq_api_key,
    model_name = "llama3-8b-8192" 
)

messages = [
    SystemMessage(content = "You are very helpful assistant"),
    HumanMessage(content='Tell me about Langchain in 1 line')
]

result = model.invoke(messages)

messages.append(AIMessage(content=result.content))

print(messages)