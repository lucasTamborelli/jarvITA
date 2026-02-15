from functions import *
from date_interpreter import *
from db import *
import llm_classificator as llm
import ast

if __name__ == '__main__':

	clasf_model = Classifier(200, 'c1')
	clasf_model.train()

	date_model = DateClassifier()

	# teste
	db = Database()
	evento1 = Event()
	evento1.name = "lista mat42"
	evento1.category = "ita"
	db.create_event(evento1)

	
	while True:
		instruction = input("\nInstruction:\n")

		clas = clasf_model.model.predict([instruction])
		date_model.extract_date(instruction)

		print("classification: ", clas, "\ndates: ", date_model.parsed)
        
		result = ast.literal_eval(llm.response(instruction))
		print(result)
		
		if clas[0] == 'create':
			event = Event()
			event.datetime = date_model.parsed[0]
			event.name = result[0]
			event.category = result[1]
			event.subcategory = result[2]
			db.create_event(event)

		elif clas[0] == 'delete':
			continue

		elif clas[0] == 'edit':
			continue

		elif clas[0] == 'search':
			continue