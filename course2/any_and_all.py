# all: 接收一个iterable, 返回一个True/False
# list comprehension: list的推导
print("返回False, 因为有一个0, 0被称为 Falsey", all([0, 1, 4, 10]))

# 所有的名字都是以'C'开头
people = ['Charlie', 'Casey', 'Cody', 'Carly', 'Cristina']
print(all([name[0] == 'C' for name in people]))

# 判断list中所有的数字都是偶数
nums = [2, 60, 26, 18]
print(all([num % 2 == 0 for num in nums]))

# 判断list中有存在偶数
print(any([num % 2 == 1 for num in nums]))
print((num % 2 == 0 for num in nums))


def is_all_strings(iterable):
    # return all(str(obj).isalpha() for obj in iterable)
    return all(type(obj) == str for obj in iterable)


print(is_all_strings([2, 'a', 'b', 'c']))
