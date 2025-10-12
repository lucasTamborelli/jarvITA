from functions import *

if __name__ == '__main__':

    clasf_model = classifier_model()
    trained_model = train_model(clasf_model)

    classifier_report(trained_model)

    while True:
        instruction = input("\nInstruction:\n")
        
        clas = trained_model.predict([instruction])
        print("classification:", clas)