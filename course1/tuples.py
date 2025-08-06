# tuples -> immutable, ordered, collections
# 像list一样, tuples是有序的, 有索引的的集合
# 不像list一样, tuples是immutable的, 一旦创建了, 不能修改

# 只有一个元素的tuple的创建方式:
single_tuple = ('first',)
single_tuple = 'first',
print(type(single_tuple))


# what we can do with tuples
colors = ('red', 'orange', 'yellow')
print("tuple是一个indexed Collection, 所以可以根据下标: ", colors[0])

# slices
print("slices一个tuple", colors[1:3])

# index
print("查看元素的索引位置, colors.index('red'):", colors.index('red'))

# in
print("查看元素在不在tuple中, 'red' in colors:", 'red' in colors)

# for 循环
for color in colors:
    print(color)


# 为什么要使用tuples ?
# 1. 它比list效率更高
# 2. 有些数据不需要变化的, 可以用它
# 3. tuples可以用作字典里面的key, list不行
# 4. 不得不用, 例如, dict.items 返回一个tuples
