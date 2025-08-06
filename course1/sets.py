# unordered collections with no duplicated elements, 无序的/不重复的元素
# only immutable elements, 只能包含不可改变的元素

# 创建一个set, 不能用evens = {}, 这样写是一个dict
evens = set()
evens = {2, 4, 6}

# 添加元素
# 添加元素
# 添加元素
evens.add(12)
print(evens)

# set里面不能添加list, 不能添加dict, 但是可以添加tuple
# evens.add({1: '1', 2: '2'})
# evens.add([1, 3])
evens.add((1, 2))
print(evens)  # {2, (1, 2), 4, 6, 12}

# 删除元素
# 删除元素
# 删除元素
remove = evens.remove((1, 2))
print(remove)  # None
print("使用remove删除一个元素, 如果元素不存在会报错. evens.remove((1, 2)): ", evens)  # {2, 4, 6, 12}

discard = evens.discard(2)
print(discard)  # None
print("使用discard删除一个元素, 不管元素存不存在, 都不报错 evens.discard(2):", evens)   # {4, 6, 12}

print(4 in evens)
print({1, 2, 3} == {1, 2, 3})
print({1, 2, 3} is {1, 2, 3})

# set 的Operator
# set 的Operator
# set 的Operator
odd = {1, 3, 5, 6}

print(evens)
# intersection: a new set containing whatever elements are in both the left and right
its = evens & odd
print(its)

# union
evens_odd = evens | odd
print(evens_odd)

# difference
difference = evens - odd
print(difference)  # all the data that is unique to evens


# set的使用场景
# set的使用场景
# set的使用场景
# 1. 使用in 很快
# 2. 去重一个list很快
# list(set(list)) 去重之后再转换成一个list






