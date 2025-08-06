def contains_purple(*args):
    for arg in args:
        return 'purple' == arg.lower()


operation_dict = {
    'add': '+',
    'subtract': '-',
    'multiply': '*',
    'divide': '/'
}


def calculate(**kwargs):
    
    operation_lookup = {
        'add': kwargs.get('first', 0) + kwargs.get('second', 0),
        'subtract': kwargs.get('first', 0) - kwargs.get('second', 0),
        'multiply': kwargs.get('first', 0) * kwargs.get('second', 0),
        'divide': kwargs.get('first', 0) / kwargs.get('second', 0)
    }
    
    is_float = kwargs.get('make_float', False)
    result = operation_lookup.get(kwargs.get('operation'))
    
    if not is_float:
        print(f'{kwargs.get("message", "The result is ")} {int(result)}')
    else:
        print(f'{kwargs.get("message", "The result is ")} {float(result)}')


calculate(make_float=True, operation='divide', first=3.5, second=5)
calculate(make_float=False, operation='add', message='You just added ', first=2, second=4)