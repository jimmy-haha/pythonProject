import random

first_roll = random.randint(1, 6)
second_roll = random.randint(1, 6)

while first_roll != 1 or second_roll != 1:

    print(first_roll, second_roll)
    first_roll = random.randint(1, 6)
    second_roll = random.randint(1, 6)

print(first_roll, second_roll)