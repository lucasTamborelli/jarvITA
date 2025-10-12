from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import joblib
import os

import dataset as ds

def classifier_model():
    model = Pipeline([
    ('tfidf', TfidfVectorizer(stop_words=None, ngram_range=(1,2))),
    ('clf', LogisticRegression(max_iter=200))
    ])
    return model


def train_model(model):
     
    if os.path.exists('classifier.pkl'):
        model = joblib.load('classifier.pkl')
        return model

    model.fit(ds.text, ds.labels)  
    joblib.dump(model, 'classifier.pkl') 
    return model


def classifier_report(model):
    X_train, X_test, y_train, y_test = train_test_split(ds.text, ds.labels, test_size=0.6, random_state=42)
    y_pred = model.predict(X_test)
    print(classification_report(y_test, y_pred))