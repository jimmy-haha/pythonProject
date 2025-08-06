# 选出偶数

nums = [1, 3, 4, 6, 90, 47, 28]
print(list(filter(lambda num: num % 2 == 0, nums)))

# 给名字小于5个字符的人选出来, 然后写一句话
names = ['Lassie', 'Colt', 'Rusty']

filter_names = list(map(lambda name: f'your instructor is {name}', filter(lambda name: len(name) <= 5, names)))
print(filter_names)