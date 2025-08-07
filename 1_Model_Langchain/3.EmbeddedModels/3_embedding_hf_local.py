from langchain_huggingface import HuggingFaceEmbeddings

embedding = HuggingFaceEmbeddings(model_name = "sentence-transformers/all-MiniLM-L6-v2")

documents = [
    "Narendra Modi is the PM of India",
    "Mera naam hai bula rkhta hu khula",
    "Ja Hind!!!!!!"
]
result = embedding.embed_documents(documents)

print(str(result))