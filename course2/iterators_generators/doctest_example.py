def add(a, b):
    """
    >>> add(2, 3)
    5
    >>> add(100, 200)
    300
    """
    return a + b


def double(values):
    """
    double the values in a list
    >>> double([1, 2, 3, 4])
    [2, 4, 6, 8]
    >>> double([])
    []
    >>> double(['a', 'b', 'c'])
    ['aa', 'bb', 'cc']
    """
    return [x + x for x in values]