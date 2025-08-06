import random

age = 21
if age > 25:
    print("come on in!")
else:
    print("go home kid!")

num = random.randint(1, 4)
if num == 3:
    print('太棒了!')
elif num == 2:
    print('===')
else:
    print("*****")

# or, and, not
print(not False)