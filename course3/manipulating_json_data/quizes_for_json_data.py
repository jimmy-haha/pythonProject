import requests

response = requests.get("https://raw.githubusercontent.com/arditsulceteaching/hosted_files/main/geo.json")
json_content = response.json()

question_id = int(input("PLEASE INPUT THE QUESTION ID \n"))

question_found = None
original_question = None
correct_answer = None

for quiz in json_content['quizzes']:
    for question in quiz['questions']:
        if question_id == question['id']:
            question_found = True
            original_question = question.get('question')
            correct_answer = [key for key, value in question['choices'].items() if value][0]
            
if question_found:
    print(original_question)
    print(correct_answer)
else:
    print("question not found")
        





