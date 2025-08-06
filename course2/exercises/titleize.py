"""
titleize('this is awesome') # "This Is Awesome"
titleize('oNLy cAPITALIZe fIRSt') # "ONLy CAPITALIZe FIRSt"
"""


def titleize(string):
    words = string.split()
    
    capitalized_word = []
    for word in words:
        new_word = word.upper()[0] + word[1:]
        capitalized_word.append(new_word)
        
    return " ".join(capitalized_word)
