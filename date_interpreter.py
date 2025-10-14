import datetime
import spacy


from dateparser import parse


today = datetime.datetime(2025, 10, 13)


nlp = spacy.load("en_core_web_sm")

text = "change the event named 'call my mom' from tomorrow 12h to next Friday 3 PM"

dt = parse(text) #
print(dt, "\n\n") 

doc = nlp(text)
for ent in doc.ents: print(ent.text, ent.label_)