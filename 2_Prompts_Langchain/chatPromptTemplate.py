from langchain_core.prompts import ChatPromptTemplate

chat_template = ChatPromptTemplate([
    ('system' , 'You are a helpful expert in {domain}'),
    ('human' , 'Explain in simple terms what is {topic}')
    
])

prompt = chat_template.invoke({
    'domain' : 'cricket',
    'topic' : 'LBW'
})

print(prompt)