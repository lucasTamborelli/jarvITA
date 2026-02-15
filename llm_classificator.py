import ollama

def response(input: str):
	prompt = f"""
	Extract from user's input: 'name', 'category', 'subcategory', 'date'.
	User input:
	{input}
	Answer: MUST be only an array:
	['name', 'category''subcategory', 'date']
	"""
	response = ollama.chat(
            model='gpt-oss:120b-cloud',
            messages=[
                {'role': 'system', 'content': prompt}
            ]
        )
	return response['message']['content']