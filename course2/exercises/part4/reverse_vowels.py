"""
reverse_vowels("Hello!") # "Holle!"
reverse_vowels("Tomatoes") # "Temotaos"
reverse_vowels("Reverse Vowels In A String") # "RivArsI Vewols en e Streng"
reverse_vowels("aeiou") # "uoiea"
reverse_vowels("why try, shy fly?") # "why try, shy fly?"
"""


def reverse_vowels(letters):
    vowels = ['a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U']
    
    vowel_letters = []
    replace = letters
    for i, letter in enumerate(letters):
        if letter in vowels:
            vowel_letters.append(letter)
            replace = replace.replace(letter, '-')
    
    vowel_letters.reverse()
    
    for reverse in vowel_letters:
        replace = replace.replace('-', reverse, 1)


reverse_vowels("Reverse Vowels In A String")
