from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage , AIMessage , HumanMessage
from dotenv import load_dotenv
import os

load_dotenv() 

groq_api_key = os.getenv('GROQ_API_KEY')
model = ChatGroq(
    api_key = groq_api_key,
    model_name = "llama3-8b-8192" 
)

chat_history = [
    SystemMessage(content = "You are an expert in Political and Mathematical Knowledge of India"),
]
while True:
    user_input = input('You : ')
    chat_history.append(HumanMessage(content=user_input))
    if user_input == 'exit':
        break
    result = model.invoke(chat_history) 
    chat_history.append(AIMessage(content = result.content))
    print("AI : " , result.content)
print(chat_history)