import random
from abc import ABC , abstractmethod



class Runnable(ABC):
   
   @abstractmethod
   def invoke(input_data):
      pass



class NakliLLM(Runnable):
    def __init__(self):
        print('LLM Created')

    def invoke(self , prompt):
        response_list = [
            'Delhi is the capital of India',
            'Modi is the PM of India',
            'YG won the EWC Pubg Tourney',
            'Magnus Carlsen won the EWC Chess Championship',
            'My name is José Mourinho'
        ]
        return {'response':random.choice(response_list)}
    

    def predict(self , prompt):
        response_list = [
            'Delhi is the capital of India',
            'Modi is the PM of India',
            'YG won the EWC Pubg Tourney',
            'Magnus Carlsen won the EWC Chess Championship',
            'My name is José Mourinho'
        ]
        return {'response':random.choice(response_list)}
    

class NakliPromptTemplate(Runnable):
    def __init__(self , template , input_variables):
        self.template = template
        self.input_varibles = input_variables

    def invoke(self , input_dict):
       return self.template.format(**input_dict)
    
    def format(self , input_dict):
        return self.template.format(**input_dict)
    
class NakliStrOutputParser(Runnable):
    def __init__(self):
        pass

    def invoke(self , input_data):
        return input_data['response']
    

class RunnableConnector(Runnable):

    def __init__(self , runnable_list):
        self.runnable_list = runnable_list

    def invoke(self , input_data):
        for runnable in self.runnable_list:
            input_data = runnable.invoke(input_data)

        return input_data
    

template = NakliPromptTemplate(
    template='Write a {length} poem about {topic}',
    input_variables=['length' , 'topic']
)

template1 =  NakliPromptTemplate(
    template='Write a joke about the {topic}',
    input_variables=['topic']
)

template2 =  NakliPromptTemplate(
    template='Explain the following joke {response}',
    input_variables=['response']
)


llm = NakliLLM()
parser = NakliStrOutputParser()
chain1 = RunnableConnector([template1 , llm])
chain2 = RunnableConnector([template2 , llm , parser])
final_chain =  RunnableConnector([chain1 , chain2])
result = final_chain.invoke({'topic':'india'})

print(result)