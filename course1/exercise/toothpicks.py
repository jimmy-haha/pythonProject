player_1 = input("enter player 1's name: ")
player_2 = input("enter player 2's name: ")

toothpick_num = 13
current_player = player_1

while True:
    print('|' * toothpick_num)
    print(f'there are {toothpick_num} toothpicks left')
    num = int(input(f'How many do you want to take, {current_player} ?'))

    while num != 1 and num != 2 and num != 3:
        num = int(input(f'you can only choose 1, 2 or 3, {current_player}'))

    toothpick_num -= num
    if toothpick_num <= 0:
        print(f'{current_player} wins !!!')
        print('GAME OVER !!!')
        break

    if current_player == player_1:
        current_player = player_2
    else:
        current_player = player_1
