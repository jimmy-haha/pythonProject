"""
is_odd_string('a') # True
is_odd_string('aaaa') # False
is_odd_string('amazing') # True
is_odd_string('veryfun') # True
is_odd_string('veryfunny') # False
"""


def is_odd_string(letters):
    alphabets = ['', 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't',
                 'u', 'v', 'w', 'x', 'y', 'z']
    
    result = sum((alphabets.index(letter) for letter in letters.lower()))
    
    return result % 2 == 1


print(is_odd_string('veryfunny'))


def is_odd_string2(letters):
    
    result = sum((ord(letter) - 96 for letter in letters.lower())) or 0
    
    return result % 2 == 1