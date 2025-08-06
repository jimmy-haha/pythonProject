# 一个 ordered Collection of values, 可以放不同的值
# 一个 ordered Collection of values, 可以放不同的值
# 一个 ordered Collection of values, 可以放不同的值
print(list('hello'))  # 会拆开成一个个字符
range_list = list(range(3, 10))
print(range_list[0])

# list的update
# list的update
range_list[0] = 100
print(range_list[0])
print('Hello'[0])


# 给列表添加元素
# 给列表添加元素
# 给列表添加元素
cheeses = ["Brie", "Chevre", "Taleggio", "Mozzarella", "Gouda", "Manchego", "Cheddar"]
cheeses.append('hello')
print(cheeses)
people = ['江', '王', '程']
cheeses.extend(people)
print(cheeses)
cheeses.append(people)
print(cheeses)

# 给列表插入元素
# 给列表插入元素
# 给列表插入元素
range_list.insert(1, 'hi')
print(range_list)


# 给list分成slice
# 给list分成slice
# 给list分成slice
# def split_list(input_list, chunk_size):
#     return [input_list[i:i + chunk_size] for i in range(0, len(input_list), chunk_size)]
def split_list(input_list, chunk_size):
    result = []
    for i in range(0, len(input_list), chunk_size):
        result.append(input_list[i:i + chunk_size])
    return result


my_list = [1, 2, 3, 4, 5, 6, 7, 8, 9]
result = split_list(my_list, 3)
print(result)

# Python切片详解
original = [1, 2, 3, 4, 5, 6, 7, 8, 9]

print("原始列表:", original)
print("列表长度:", len(original))
print()

# 1. 理解索引（下标）
print("=== 理解索引 ===")
print("正向索引: 0, 1, 2, 3, 4, 5, 6, 7, 8")
print("对应元素: 1, 2, 3, 4, 5, 6, 7, 8, 9")
print("负向索引: -9,-8,-7,-6,-5,-4,-3,-2,-1")
print()

# 2. 负数索引的含义
print("=== 负数索引 ===")
print("original[-1] =", original[-1])  # 最后一个元素
print("original[-2] =", original[-2])  # 倒数第二个元素
print("original[-5] =", original[-5])  # 倒数第五个元素
print()

# 3. 切片语法：[start:end]
print("=== 切片语法 ===")
print("original[-5:] 的含义：")
print("  从索引 -5 开始，一直到列表结束")
print("  -5 对应的是元素", original[-5])
print("  结果:", original[-5:])  # [5, 6, 7, 8, 9]
print()

print("original[:-5] 的含义：")
print("  从列表开始，到索引 -5 之前停止（不包含-5）")
print("  -5 对应的是元素", original[-5], "，所以不包含它")
print("  结果:", original[:-5])  # [1, 2, 3, 4]
print()

# Delete 元素
# Delete 元素
seeds = ["beans", "peas", "sunflowers"]
seeds.remove("beans")  # 只删除匹配到的第一个 beans
print(seeds.pop())  # 删除最后一个, 并且返回
print(seeds.pop(0))  # 按照索引删除

# nested list
# nested list
# nested list
couples = [
    ["Jess", "Kim"],
    ["Aaron", "Hailey"],
    ["Jolene", "Dolly"]
]
# how would you access "Dolly"
print(couples[2][1])

# list operators
# list operators
# list operators
seeds = ["beans", "peas", "sunflowers"]
nums = [1, 2, 3, 4, 5]

# 数组的+, *
print(seeds + nums)
print(seeds * 2)

# java中的contains
print("beans" in seeds, 'a' in 'happy')

# count list 中某个元素的个数
print(seeds.count("beans"))
seeds.reverse()
seeds.sort(reverse=True)  # 默认是升序排列, 但是如果加上了reverse=True, 那就是倒序了

# list的对比
# list的对比
# list的对比
# compare the contents of the list
print([1, 2, 3] == [1, 2, 3], '|', [1, 2, 3] is [1, 2, 3])
print(id(seeds))

# split 成list
# split 成list
# split 成list
birthday = "03/27/2020"
print(birthday.split('/'))

# join
# join
# join
# whatever string you call it on will be used as a separator
print("=".join(seeds))  # sunflowers=peas=beans
print("=".join("hello"))  # h=e=l=l=o

# unpacking list
# unpacking list
# unpacking list
colors = [255, 45, 78]
blue, green, red = colors
print(blue, green, red)  # 255 45 78 刚好三个值, 如果variables和values不匹配怎么整?
colors.append(124)
colors.append(132)

blue, green, *red = colors
print(blue, green, red)  # 255 45 [78, 124, 132]

# copy list
# copy list
# copy list
# 通常 list2 = list1, list2只是指向list1并不是重新创建了一个新的list, 所以id是一样的, 修改一个值, 另外一个跟着变化
list1 = [12, 2, 3, 4]
list2 = list1
print(id(list1), id(list2))
print(list1 is list2)

list3 = list1.copy()
# copy之后变成了一个新的list了, 虽然不是is的关系, 但是是 == 的关系了, 但是要注意list1内部嵌套的list不会被copy, 只是引用关系了
print(id(list1), id(list3))
print(list1 is not list3, list1 == list3)

nums = [1, 2, 5, 7, 4, 6, 8, 29, 34]
print(nums[-5: -1])
