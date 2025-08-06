"""
nth(['a', 'b', 'c', 'd'], 1)  # 'b'
nth(['a', 'b', 'c', 'd'], -2) #  'c'
nth(['a', 'b', 'c', 'd'], 0)  # 'a'
nth(['a', 'b', 'c', 'd'], -4) #  'a'
nth(['a', 'b', 'c', 'd'], -1) #  'd'
nth(['a', 'b', 'c', 'd'], 3)  # 'd'
"""


def nth(lst, index):
    if index >= 0:
        return lst[index]
    else:
        reversed_lst = lst[::-1]
        return reversed_lst[abs(index) - 1]
