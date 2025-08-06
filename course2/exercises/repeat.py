"""
repeat('*', 3) # '***'
repeat('abc', 2) # 'abcabc'
repeat('abc', 0) # ''
"""


def repeat(word, times):
    
    if not times:
        return ''
    
    words = []
    for i in range(times):
        words.append(word)
    return ''.join(words)


print(repeat('*', 3))