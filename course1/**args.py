# * 收集参数, 并且放进一个tuple中 () => * 在方法定义的时候, 如果在调用方法的时候用*, 表示把list的元素分开传递 sum(*list)
# ** 收集的是keyword arguments, 并且放进一个dict= {} 中


def print_ages(**arg):
    for k, v in arg.items():
        print(f'{k} 是 {v} 岁了')


print_ages(max=76, sue=25)


def display_info(person, *args, status='single', **kwargs):
    print(f'person is:  {person}')
    print(f'status is:  {status}')
    print(f'args is:  {args}')
    print(f'kwargs is:  {kwargs}')


# positional args comes before keyword args
# keyword arguments come last
display_info('jiang', 'married', 1, 23, 12, age=28, mood='thrilled')


# gotcha, mutable default args: 根本问题是因为mutable的list -> mutable Object being used as a default value
def thrice(num, ls=[]):
    ls.append(num)
    ls.append(num)
    ls.append(num)
    return ls


print(thrice(3, ['l', 'j', 'k']))
print(thrice(99))  # [99, 99, 99]
print(thrice(2))  # [99, 99, 99, 2, 2, 2] ???


def thrice_2(num, ls=None):
    if ls is None:
        ls = []
    ls.append(num)
    ls.append(num)
    ls.append(num)
    return ls


print(thrice_2(3, ['l', 'j', 'k']))  # ['l', 'j', 'k', 3, 3, 3]
print(thrice_2(99))  # [99, 99, 99]
print(thrice_2(2))  # [2, 2, 2]


# unpacking args
# unpacking args
# unpacking args
def average(*args):
    total = 0
    for num in args:
        total += num
    return total / len(args)


print("正常情况分开传递参数, 然后*nums会把所有的参数收集到一个tuple中:", average(1, 56, 34, 28, 90))
nums = [1, 56, 34, 28, 90]
print("此时不能直接传递一个list, *nums处理不了一个list的参数, 只能在传递list的时候进行unpacking", average(*nums))

# 字典的unpacking
# 字典的unpacking
# 字典的unpacking
dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "a": 100}
dict3 = {**dict1, **dict2, "hello": "world"}
print("关于字典的unpacking: ", dict3)


