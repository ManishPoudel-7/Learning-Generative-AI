from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
import os

load_dotenv()
groqKey = os.getenv('GROQ_API_KEY')

model = ChatGroq(
    api_key= groqKey,
    model_name = "llama3-8b-8192"
)

prompt = PromptTemplate(
    template = "Generate exactly one dramatic and poetic title for this topic. Provide only the title with no additional text or alternatives \n {topic} ",
    input_variables=['topic']
)

topic  = input("Enter the topic ")

formattedPrompt = prompt.format(topic = topic)

blogTitle = model.invoke(formattedPrompt)

print(blogTitle.content)