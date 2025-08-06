"""
vowel_count('awesome') # {'a': 1, 'e': 2, 'o': 1}
vowel_count('Elie') # {'e': 2, 'i': 1}
vowel_count('Colt') # {'o': 1}

def vowel_count(string):
    lower_s = string.lower()
    return {letter: lower_s.count(letter) for letter in lower_s if letter in "aeiou"}
"""


def vowel_count(string):
    vowels = ['a', 'e', 'i', 'o', 'u']
    dic = {}
    for char in string:
        if char in vowels:
            dic[char] = string.lower().count(char)
    
    return dic
