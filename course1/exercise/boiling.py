
unit = input('what unit are you using? \n')
temp = int(input('what temperature is the water? \n'))

if unit == 'f':
    if temp == 212:
        print('water is boiling')
    else:
        print('water is not boiling, must hit 212f')
elif unit == 'c':
    if temp == 100:
        print('water is boiling')
    else:
        print('water is not boiling, must hit 100c')
elif unit == 'k':
    if temp == 373:
        print('water is boiling')
    else:
        print('water is not boiling, must hit 373k')
else:
    print("I don't know those unit")