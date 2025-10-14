from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import joblib
import os


import dataset as ds



# class Model:
#     def __init__(self):
#         self.is_trained = False
#         self.model = None


class Classifier():
    def __init__(self, maxIter: int, name: str): # override, super
        
        self.model = Pipeline([
            ('tfidf', TfidfVectorizer(stop_words=None, ngram_range=(1,2))),
            ('clf', LogisticRegression(max_iter=maxIter))
        ])
        self.weights = None
        self.name = name

    def load(self):
        if os.path.exists(f'{self.name}.pkl'):
            self.weights = joblib.load(f'{self.name}.pkl')
            self.is_trained = True
            return

    def train(self): 
        self.weights = self.model.fit(ds.text, ds.labels)  
        joblib.dump(self.weights, f'{self.name}.pkl') # dump direto sobreescrevendo? 
        return
    
    def report(self) -> str:
        _, X_test, _, y_test = train_test_split(ds.text, ds.labels, test_size=0.6, random_state=42)
        if not self.is_trained(): return     
        y_pred = self.weights.predict(X_test)
        return classification_report(y_test, y_pred)
    
    def is_trained(self) -> bool:
        return not self.weights