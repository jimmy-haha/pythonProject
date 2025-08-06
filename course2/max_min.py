# max需要传入一个iterable, list, tuple, str, dict, set
print(max('a', 'e', 'o'))

#
names = ['Arya', 'Samson', 'Dora', 'Tim', 'Ollivander']
print("名字最长的是哪一位? ", max(names, key=lambda name: len(name)))
print("名字最长的是哪一位? ", max(len(name) for name in names))


# 返回绝对值最大的
# max_magnitude([300, 20, -900])   #900
# max_magnitude([10, 11, 12])   #12
# max_magnitude([-5, -1, -89])   #89
def max_magnitude(numbers):
    # return max(list(map(lambda num: abs(num), numbers)))
    return max((abs(num) for num in numbers))


print(max_magnitude([300, 20, -900]))
print(max_magnitude([10, 11, 12]))
print(max_magnitude([-5, -1, -89]))


# sum 方法: 返回所有偶数的和, 如果没有偶数返回0
def sum_even_values(*args):
    return sum(filter(lambda num: num % 2 == 0, args), 0)


print(sum_even_values(1, 2, 3, 4, 5, 6))  # 12
print(sum_even_values(4, 2, 1, 10))  # 16
print(sum_even_values(1))  # 0


def sum_floats(*args):
    return sum(float(num) for num in args if type(num) is float)