import random

class NakliLLM:

    def __init__(self):
        print('LLM Created')

    def predict(self , prompt):
        response_list = [
            'Delhi is the capital of India',
            'Modi is the PM of India',
            'YG won the EWC Pubg Tourney',
            'Magnus Carlsen won the EWC Chess Championship',
            'My name is José Mourinho'
        ]

        return {'response':random.choice(response_list)}
    

class NakliPromptTemplate:
    def __init__(self , template , input_variables):
        self.template = template
        self.input_varibles = input_variables

    def format(self , input_dict):
        return self.template.format(**input_dict)

class NakliLLMChain:

  def __init__(self, llm, prompt):
    self.llm = llm
    self.prompt = prompt

  def run(self, input_dict):

    final_prompt = self.prompt.format(input_dict)
    result = self.llm.predict(final_prompt)

    return result['response']


template = NakliPromptTemplate(
    template='Write a {length} poem about {topic}',
    input_variables=['length' , 'topic']
)

llm = NakliLLM()

chain = NakliLLMChain(llm, template)

chain.run({'length':'short', 'topic': 'india'})


prompt = template.format({'length':'short' , 'topic':'Football'})

