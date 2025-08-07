from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import Field , BaseModel
from dotenv import load_dotenv
import os

load_dotenv()

hfKey = os.getenv('HUGGINGFACEHUB_ACCESS_TOKEN')
groqKey = os.getenv('GROQ_API_KEY')

model = ChatGroq(
    api_key= groqKey,
    model_name =  "llama3-8b-8192"
)


class Person(BaseModel):
    name : str = Field(description='Name of the person')
    age : int = Field(gt=18 , description='Age of the person')
    city : str = Field(default='Delhi' , description='Name of the city person is living in')


parser = PydanticOutputParser(pydantic_object=Person)

template = PromptTemplate(
    template= "Generate the name , age , city and {occupation} of a fictional person \n {format_instruction}",
    input_variables=['occupation'],
    partial_variables={'format_instruction':parser.get_format_instructions()}
)

prompt = template.invoke({'occupation':'Mechanic'})

result = model.invoke(prompt)

finalResult = parser.parse(result.content)

print(finalResult)