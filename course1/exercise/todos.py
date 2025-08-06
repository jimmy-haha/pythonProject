header = """
  _____         _           
 |_   _|__   __| | ___  ___ 
   | |/ _ \ / _` |/ _ \/ __|
   | | (_) | (_| | (_) \__ \\
   |_|\___/ \__,_|\___/|___/

"""
print(header)

todos = []
tips = ["TODO LIST HELP", "Type 'q' to quit", "To add a todo to the list, type it and hit enter",
        "To complete a todo enter its number"]
completed = []
while True:
    # 刚进来, []是空的不会打印任何东西
    for i in range(len(todos)):
        print(f'{i + 1}) {todos[i]}')
    print('*' * 30)
    print("Enter a command. Type 'h' for help: ")
    todo = input('> ')
    if todo == 'q':
        break
    elif todo == 'h':
        for tip in tips:
            print(tip)
    elif todo.isnumeric():
        idx = int(todo) - 1
        if idx <= len(todos):
            task = todos.pop(idx)
            completed.append(task)
        else:
            print("THERE IS NO TODO WITH THAT NUMBER!")
    else:
        todos.append(todo)
if completed:
    for task in completed:
        print("Today you completed 5 todos: ")
        print(f'* {task}')
