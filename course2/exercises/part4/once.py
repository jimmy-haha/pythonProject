"""
def add(a,b):
    return a+b

oneAddition = once(add)

oneAddition(2,2) # 4
oneAddition(2,2) # None
oneAddition(12,200) # None
"""


def add(a, b):
    return a + b


def once(fn):
    invoked = False
    
    def inner(a, b):
        nonlocal invoked
        if not invoked:
            invoked = True
            return fn(a, b)
    
    return inner


oneAddition = once(add)

print(oneAddition(2, 2))  # 4
print(oneAddition(2, 2))  # None


def once_fixed_v2(fn):
    state = {'invoked': False}  # 使用字典存储状态
    
    def inner(a, b):
        if not state['invoked']:
            state['invoked'] = True
            return fn(a, b)
        else:
            print("函数已经被调用过了")
            return None
    
    return inner
