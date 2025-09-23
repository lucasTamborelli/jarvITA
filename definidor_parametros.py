from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import numpy as np
import joblib
import os

import dataset2
tokens, labels = [], []
for words, labs in dataset2.dataset:
    tokens.extend(words)
    labels.extend(labs)

tokens = np.array(tokens)
labels = np.array(labels)


# fasendo a mesma merda do outro
modelo = Pipeline([
    ('tfidf', TfidfVectorizer(analyzer='char', ngram_range=(2,4))),  # n-gramas de caracteres
    ('clf', LogisticRegression(max_iter=500))
])

#treinar
modelo.fit(tokens, labels)
if os.path.exists("modelo_def.pkl"):
    modelo = joblib.load("modelo_def.pkl")
else:
    modelo.fit(tokens, labels)
    joblib.dump(modelo, "modelo_def.pkl")

modelo.fit(tokens, labels)

# --------- TESTANDO COM LLM ---------- #
import ollama
def resposta_simples(prompt: str) -> str:
    
    prompt_final = f"""
    Você vai receber um array de palavras que formam uma frase. 
    Clasifique cada uma das palavras com alguma dessas opções: ["esfera", "acao", "data", "O"]

    Observe um exemplo de classificação:
    ["adicione", "um", "evento", "na", "sexta", "feira", "na", "faculdade"]
    resposta:
    ["acao", "O", "O", "O", "data", "data", "O", "esfera"]

    agora faça para {prompt}
    """

    resposta = ollama.chat(
        model="llama3",
        messages=[{"role": "user", "content": prompt_final}]
    )
    return resposta["message"]["content"].strip()


while True:
    comando = input('Mande uma frase:\n')
    comando = comando.split(sep = ' ')

    print(resposta_simples(comando))
    for token in comando:
        pred = modelo.predict([token])[0]
        print(f"{token:12} - {pred}")

