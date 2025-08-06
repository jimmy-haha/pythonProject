"""
two_list_dictionary(['a', 'b', 'c', 'd'], [1, 2, 3]) # {'a': 1, 'b': 2, 'c': 3, 'd': None}
two_list_dictionary(['a', 'b', 'c']  , [1, 2, 3, 4]) # {'a': 1, 'b': 2, 'c': 3}
two_list_dictionary(['x', 'y', 'z']  , [1,2]) # {'x': 1, 'y': 2, 'z': None}
"""
list1 = ['a', 'b', 'c']
list2 = [1, 2]

print(list(zip(list1, list2)))


def two_list_dictionary(keys, values):
    dic = {}
    
    for i, key in enumerate(keys):
        try:
            dic[key] = values[i]
        except IndexError:
            dic[key] = None
    
    return dic
