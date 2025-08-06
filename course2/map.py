# map 跟java还不一样, 它的key是一个fn/lambda, value是一个iterable
# 这个 lambda num: num - 1可以写成一个fn 传进去
def decrement_list(nums):
    return list(map(lambda num: num - 1, nums))


print(decrement_list([1, 2, 3, 4]))

# 使用Map, 得到last name
name_dict = [
    {"first": "江", "last": "攀"},
    {"first": "江", "last": "知墨"},
    {"first": "胡", "last": "放"}
]

print(list(map(lambda dic: dic.get('last'), name_dict)))


