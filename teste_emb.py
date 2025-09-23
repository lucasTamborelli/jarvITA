from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import OllamaEmbeddings
from langchain_core.documents import Document

import os
import pickle
import dataset1


vector_db_file = "vector_db.pkl"
if os.path.exists(vector_db_file):
    with open(vector_db_file, "rb") as f:
        vectordb = pickle.load(f)
else:
    embeddings = OllamaEmbeddings(model="mxbai-embed-large")

    documents = []
    for label, frases in dataset1.dataset.items():
        for frase in frases:
            documents.append(Document(page_content=frase, metadata={"classe": label}))
    vectordb = FAISS.from_documents(documents, embeddings)

    with open(vector_db_file, "wb") as f:
        pickle.dump(vectordb, f)

while True:        
    frase = input("OK! Mande um comando para classificar:")

    retriever = vectordb.as_retriever(search_kwargs={"k": 1})
    result = retriever.get_relevant_documents(frase)

    # Classe mais próxima
    classe_predita = result[0].metadata["classe"]

    print(classe_predita)
