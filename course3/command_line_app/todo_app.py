from datetime import datetime

todo_list = []
while True:
    input_todo = input("PLEASE INPUT YOU TODO LIST, TYPE 'DONE' TO SAVE AND EXIT\n")
    if input_todo.lower() == "done":
        break
    
    todo_list.append(input_todo)

filename = datetime.now().strftime("%A")

with open(f"{filename}.txt", "w") as file:
    file.write("\n".join(todo_list))
