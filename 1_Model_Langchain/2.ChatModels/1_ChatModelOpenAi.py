from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model = "gpt-4" , temperature = 1.9 , max_completion_tokens=10)#ranges from 0-2 if you want same o/p for 1 i/p everytime we use 0 and move towards 2 for however much we want the difference
# tokens can be roughly understood as the out put words we get not exactly words but for basic understanding use cause we get charged acc to the token we fetch so we limit for better cost efficiency
result = model.invoke("What is the capital of USA")

print(result)