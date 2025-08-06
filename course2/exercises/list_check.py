"""
list_check([[],[1],[2,3], (1,2)]) # False
list_check([1, True, [],[1],[2,3]]) # False
list_check([[],[1],[2,3]]) # True

def list_check(vals):
    return all(type(l) == list for l in vals)
"""


def list_check(nested_list):

    return all((isinstance(element, list) for element in nested_list))
