from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain.output_parsers import StructuredOutputParser , ResponseSchema
from dotenv import load_dotenv
import os

load_dotenv()

hfKey = os.getenv('HUGGINGFACEHUB_ACCESS_TOKEN')
groqKey = os.getenv('GROQ_API_KEY')

model = ChatGroq(
    api_key= groqKey,
    model_name =  "llama3-8b-8192"
)

schema = [
    ResponseSchema(name = 'fact1' , description='Fact 1 about the topic'),
    ResponseSchema(name = 'fact2' , description='Fact 2 about the topic'),
    ResponseSchema(name = 'fact3' , description='Fact 3 about the topic')
]

parser = StructuredOutputParser.from_response_schemas(schema)

template = PromptTemplate(
    template = 'Give me 3 facts about the {topic} \n\n {format_instruction}',
    input_variables=['topic'],
    partial_variables={'format_instruction':parser.get_format_instructions()}
)

prompt = template.invoke({'topic':'India'})

result = model.invoke(prompt)
final = parser.parse(result.content)
print(final)