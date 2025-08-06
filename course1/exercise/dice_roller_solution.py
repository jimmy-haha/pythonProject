import random

die_num = int(input('how many dices are we rolling? \n'))
side_num = int(input('how many sides for each die? \n'))


while True:
    result = '|'
    for die in range(die_num):
        num = str(random.randint(1, side_num)) + '|'
        result = result + num
    print(result)
    reply = input("are we continuing ? (q to quit)")
    if reply == 'q':
        break
