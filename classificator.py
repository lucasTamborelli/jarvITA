from functions import *
from date_interpreter import *

if __name__ == '__main__':

    clasf_model = Classifier(200, 'c1')
    clasf_model.train()


    
#    print(clasf_model.report())


    date_model = DateClassifier()

    while True:
        instruction = input("\nInstruction:\n")
        
        clas = clasf_model.model.predict([instruction])
        date_model.extract_date(instruction)

        print("classification: ", clas, "\n datas: ", date_model.parsed)
        
