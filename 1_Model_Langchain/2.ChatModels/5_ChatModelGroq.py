from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")


model = ChatGroq(
    api_key = groq_api_key,
    model_name = "llama3-8b-8192"
)
result = model.invoke("What is the capital of India")
print(result.content)           

