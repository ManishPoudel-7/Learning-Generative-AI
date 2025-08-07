from langchain_community.document_loaders import PyPDFLoader    #type: ignore

loader = PyPDFLoader('Terms.pdf')

docs = loader.load()

print(len(docs))

print(docs[0].page_content)
print(docs[1].metadata)