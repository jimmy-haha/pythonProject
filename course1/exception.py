# break the code, stop the execution
# break the code, stop the execution
# break the code, stop the execution

# how do we get a TypeError ?
# print(1 + 'h')

# how do we get a nameError
# name

# how do we get an indexError
# 'hello'[100]

# how do we get a syntaxError
# for i range(10)
#     print(i)

# valueError
# int('h')

# keyError
# d = {1: 'one'}
# d[2]

user_input = input("PLEASE ENTER A NUMBER: ")
try:
    print("you just input: ", int(user_input))
except ValueError:
    print("exception happened, you just input: ", user_input)
except EOFError:
    print("exception happened, you just pressed ctl + D")

