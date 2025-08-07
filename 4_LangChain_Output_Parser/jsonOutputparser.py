from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from dotenv import load_dotenv
import os

load_dotenv()

hfKey = os.getenv('HUGGINGFACEHUB_ACCESS_TOKEN')
groqKey = os.getenv('GROQ_API_KEY')

model = ChatGroq(
    api_key= groqKey,
    model_name =  "llama3-8b-8192"
)

parser = JsonOutputParser()
template1 = PromptTemplate(
    template='Give me the name, age and occupation of a fictional person \n {format_instruction}',
    input_variables= [],
    partial_variables={'format_instruction':parser.get_format_instructions()}
)

prompt = template1.format()
result = model.invoke(prompt)

final_result =  parser.parse(result.content)
print(final_result)