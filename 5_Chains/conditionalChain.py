from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain.schema.runnable import RunnableParallel , RunnableBranch , RunnableLambda
import os
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel , Field
from typing import Literal

load_dotenv()
groqKey = os.getenv('GROQ_API_KEY')

model1 = ChatGroq(
    api_key= groqKey,
    model_name = "llama3-8b-8192"
)
parser1 = StrOutputParser()

class Feedback(BaseModel):
    sentiment : Literal['positive','negative'] = Field(description='Provide the sentiment of the received feedback')

parser2 = PydanticOutputParser(pydantic_object=Feedback)

prompt1 = PromptTemplate(
    template = 'Provide the sentiment of the received feedback into postive or negative \n {feedback} \n {format_instruction}',
    input_variables=['feedback'],
    partial_variables={'format_instruction':parser2.get_format_instructions()}
)

classifier_chain = prompt1 | model1 | parser2

prompt2 = PromptTemplate(
    template = 'You received positive feedback. Write a single, brief, and authentic response (1-2 sentences maximum) to this feedback:\n {feedback}',
    input_variables=['feedback']
)

prompt3 = PromptTemplate(
    template = 'You received negative feedback. Write a single, brief, and authentic response (1-2 sentences maximum) to this feedback:\n {feedback}',
    input_variables=['feedback']
)

branch_chain = RunnableBranch(
    #(condtion , which chain to send)
    (lambda x:x.sentiment == 'positive' , prompt2 | model1| parser1),
    (lambda x:x.sentiment == 'negative' , prompt3 | model1 | parser1),
    # at last default chain
    RunnableLambda(lambda x : "Could not find any sentiment")
)


final_chain = classifier_chain | branch_chain

text = """
 Your presentation yesterday was quite an experience that really caught everyone's attention. The way you approached the topic was certainly different from what we usually see around here. I have to say, your confidence during the delivery was impressive, even when some of the audience members seemed a bit surprised by your interpretations. The visual aids you chose were definitely bold choices that made people take notice. Your timing was interesting too - finishing exactly at the hour mark showed good planning. The Q&A session afterwards was particularly engaging, with lots of animated discussions among the attendees. I think your unconventional methods really made an impact on the room. Some colleagues mentioned they'd never experienced anything quite like it before. The feedback forms should be interesting to read once they're compiled. Overall, it was certainly a presentation that won't be forgotten anytime soon.
"""

result = final_chain.invoke({'feedback':text})
print(result)