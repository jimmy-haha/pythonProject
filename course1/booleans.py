# True, False
# >, <, >=, <=, ==, !=

# identity: is 评估内存中的两个对象是不是一样的
print(4.00 == 4)  # True

# Python 把以下对象视为“False”：
# []（空列表）
# {}（空字典）
# ""（空字符串）
# 0, 0.0
# None
# False
# 其他的都会被当作 True。
# False-y
print(bool(0))
print(bool(0.0))
print(bool([]))
print(bool({}))
print(bool(range(0)))
print(bool(''))
print(bool(""))
print(bool(""""""))
print(bool(None))
print(bool(()))
print(bool(set()))

# in
print('a' in 'bat')
print(ord('a'))
print(ord('A'))
print(ord('a') < ord('A'))  # 比较Unicode大小



