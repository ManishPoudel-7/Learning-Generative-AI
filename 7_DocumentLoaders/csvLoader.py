from langchain_community.document_loaders import CSVLoader   #type: ignore


loader = CSVLoader(file_path = 'first.csv')

data = loader.load()

print(len(data))