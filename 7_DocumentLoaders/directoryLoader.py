from langchain_community.document_loaders import PyPDFLoader , DirectoryLoader      #type: ignore

loader = DirectoryLoader(
    path = 'Books',
    glob = '*.pdf',
    loader_cls = PyPDFLoader
)

docs = loader.lazy_load()

for document in docs:
    print(document.metadata)