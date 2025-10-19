import datetime
import spacy
import dateparser

class DateClassifier:
    def __init__(self):
        self.nlp = spacy.load("en_core_web_sm")

    def extract_date(self, text: str):
        self.dates = []
        self.parsed = []

        doc = self.nlp(text)
        for ent in doc.ents: 


            # so ta vendo as datas ----> AINDA NAO VE label_ == time
            print(ent, ent.label_)
            if ent.label_ == 'DATE':
                self.dates.append(ent.text)
                self.parsed.append(dateparser.parse(ent.text))


                # corrigindo quando nao entende data relativa
                if dateparser.parse(ent.text) == None:
                    self.parsed.pop()
                    self.parsed.append(self.relative_date(ent.text))
                    

    # pensando em algum jeito para as datas relativas:
    def ref_date(self):
        self.today = datetime.datetime.now()
        self.weekday = self.today.weekday()
    

    def relative_date(self, date: str):
        self.ref_date()
        words = date.lower().split()
        for ref_word in ['next', 'last', 'this']:
            if ref_word in words: break
        
        weekmap = {'monday': 1, 'tuesday': 2, 'wednesday': 3, 'thursday': 4, 'friday': 5, 'saturday': 6, 'sunday': 7}

        for day in weekmap: 
            if day in words: break

        if ref_word == 'next':
            quant = (weekmap[day] - self.weekday) % 7 
            return self.today + datetime.timedelta(days=quant)

        # IFS ???? SERA que faz sentido?




if __name__ == '__main__':

    t = "delete the 2 PM event from today"

    date_model = DateClassifier()
    date_model.extract_date(t)

 
