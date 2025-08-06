nums = [1, 3, 34, 23, 34, 8, 3, 6]
print("sorted不改变原来nums的顺序", sorted(nums))
print("原来nums的顺序", nums)
print("sort改变原来nums的顺序", nums.sort(), nums)

# nums.sort() 只能是list, 而sorted方法可以接受一个tuple, 返回一个list
print(sorted((3, 2, 6, 56, 23, 54, 31), reverse=True))


# 如何sorted一个dict的list?
users = [
    {'username': 'samuel', 'tweets': ['I love cake', 'I love flower'], 'color': 'blue'},
    {'username': 'katie', 'tweets': ['I love my cat'], 'color': 'red'},
    {'username': 'jeff', 'tweets': [], 'color': 'pink'},
    {'username': 'doggo_luvr', 'tweets': ['dogs are the best', 'it is a beautiful day', 'I like this place'],
     'color': 'purple'}
]

print('根据tweets的个数来反向排序', sorted(users, key=lambda user: user['tweets'], reverse=True))
print('根据名字来排序, 并且只输出username',
      list(map(lambda user: user.get('username'), sorted(users, key=lambda user: user.get('username', 1)))))
