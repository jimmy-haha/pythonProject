# 跟list不一样, dic的存储更像是一个java中的一个对象, key-value pairs
# dict的key要求是 immutable value: [string, int, boolean, tuple]
# list不能作为dict的key, 因为list不能做hash处理


# accessing data的方式都用通过 dict[key], 如果用一个不存在的key, 会报错
# accessing data的方式都用通过 dict[key], 如果用一个不存在的key, 会报错
# accessing data的方式都用通过 dict[key], 如果用一个不存在的key, 会报错
scores = {"harry": 99, "frodo": 78, "arya": 88}
print("获取一个字典值: scores['frodo'] =", scores["frodo"])

scores['frodo'] = 100
print("修改一个字典值: scores['frodo'] =", scores['frodo'])

scores['frodo'] += 5
print("还可以直接进行 += 处理, scores['frodo'] = ", scores['frodo'])

# 添加key-value pair
# 添加key-value pair
# 添加key-value pair
scores['江'] = 109
scores[1] = 100
scores['age'] = '八十五'
print(scores)

# 判断key是否存在, 用in关键字, 仅仅去检查所有的keys
# 判断key是否存在, 用in关键字, 仅仅去检查所有的keys
print("判断\'江\'是否存在: \'江\' in scores: ", '江' in scores)

# 可以用get方法, 返回value或者是返回None, 如果直接用scores[不存在的key], 会报key error
# 可以用get方法, 返回value或者是返回None, 如果直接用scores[不存在的key], 会报key error
print("判断\'王\'是否在dict中: scores.get(王): ", scores.get('王'))
print("判断\'王\'是否在dict中: scores.get(江): ", scores.get('江'))

# 移除key-value pair
# 移除key-value pair
# 移除key-value pair
# 使用pop(key), 如果key不存在就会报错, how could remove a thing that is not there ?
value = scores.pop('江')
print("scores.pop('江'), 被删除了返回一个value:", value, "再次去获取:", scores.get('江'))

pop_item = scores.popitem();
print("利用pop item返回最后的一个key-value pair: ", pop_item)

# 删除
# 删除
# 删除
del scores['frodo']
print(scores.get('frodo'))

print("=========================")
# iterating a dict, 遍历
# iterating a dict, 遍历
# iterating a dict, 遍历
# keys(), values(), items()
for name in scores.keys():  # 默认情况下你循环一个dict就是循环keys, scores.keys()的数据结构是: dict_keys([elements]), 但是它是可以循环的
    print(name)

for score in scores.values():
    print(score)

for item in scores.items():
    print(f'{item[0]} - {item[1]}')

for name, score in scores.items():
    print(f'{name} = {score}')

# dict update dict, 两个字典更新
# dict update dict, 两个字典更新
# dict update dict, 两个字典更新
dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "a": 100}
dict3 = {**dict1, **dict2}
print("dict3的值是通过**生成一个新的dict的, 如果key有冲突, 后面的更新前面的: ", dict3)
dict4 = dict1 | dict2
print("dict4是通过 | 好生成一个新的dict: ", dict4)

# 上面两种方式生成一个新的dict, 下面的update是会更新一个existing dict
# whatever comes second is going to win in the case of a duplicated key
dict1.update(dict2)
print(dict1)

# 不完全对！`dict()` 比较灵活，可以处理多种情况：
# # dict() 可以处理的类型

# ## 1. 元组的数组（最常见）
pairs = [('a', 1), ('b', 2), ('c', 3)]
result = dict(pairs)
print(result)  # {'a': 1, 'b': 2, 'c': 3}

# ## 2. 列表的数组
pairs = [['a', 1], ['b', 2], ['c', 3]]
result = dict(pairs)
print(result)  # {'a': 1, 'b': 2, 'c': 3}

# ## 3. 任何可迭代对象，只要每个元素有两个值
# 字符串（每个字符串有2个字符）
pairs = ['ab', 'cd', 'ef']
result = dict(pairs)
print(result)  # {'a': 'b', 'c': 'd', 'e': 'f'}

# 生成器
pairs = ((x, x * 2) for x in range(3))
result = dict(pairs)
print(result)  # {0: 0, 1: 2, 2: 4}

# ## 4. 关键字参数
result = dict(a=1, b=2, c=3)
print(result)  # {'a': 1, 'b': 2, 'c': 3}

# ## 5. 另一个字典
original = {'a': 1, 'b': 2}
result = dict(original)
print(result)  # {'a': 1, 'b': 2}

# # dict() 不能处理的类型
# ## ❌ 字典的数组
dict_list = [{'a': 1}, {'b': 2}, {'c': 3}]
# dict(dict_list)  # 报错！

# ## ❌ 单个值的数组
single_values = [1, 2, 3]
# dict(single_values)  # 报错！

# ## ❌ 超过两个值的元组数组
triple_values = [('a', 1, 'extra'), ('b', 2, 'extra')]
# dict(triple_values)  # 报错！

# **`dict()` 需要的是：每个元素都能被解包成恰好两个值的可迭代对象**
# 这些都可以被解包成两个值
('a', 1)  # 元组
['a', 1]  # 列表
'ab'  # 字符串
range(2)  # 可迭代对象 [0, 1]

# 所以这些都可以工作
dict([('a', 1), ['b', 2], 'cd'])  # {'a': 1, 'b': 2, 'c': 'd'}

# 所以更准确的说法是：**`dict()` 需要一个可迭代对象，其中每个元素都可以被解包成恰好两个值**。
