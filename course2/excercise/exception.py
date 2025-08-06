import pdb


def divide(a, b):
    try:
        pdb.set_trace()
        result = a/b
    except (ZeroDivisionError, TypeError) as err:
        print('do not divide by zero please')
        print(err)
    else:
        print(f'没有异常走这里, 得出结果是: {result}')
        return result
    finally:
        print('这里总是会执行')
        
        
print(divide(10, 2))