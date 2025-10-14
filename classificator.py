from functions import *

if __name__ == '__main__':

    clasf_model = Classifier(200, 'c1')
    clasf_model.load()

    print(clasf_model.report())

    while True:
        instruction = input("\nInstruction:\n")
        
        clas = clasf_model.model.predict([instruction])
        print("classification:", clas)

