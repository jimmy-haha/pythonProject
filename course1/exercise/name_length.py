from random import random, randint

first_name = input("PLEASE ENTER YOUR FIRST NAME!\n")
last_name = input("PLEASE ENTER YOUR LAST NAME!\n")

name_length = len(first_name) + len(last_name)

if name_length == 12:
    print(f'{first_name} {last_name} IS EXACTLY THE AVERAGE LENGTH OF AMERICAN NAME')
elif name_length > 12:
    print("GREATER THAN AVERAGE")
else:
    print("do straight else, SHORTER THAN AVERAGE")







