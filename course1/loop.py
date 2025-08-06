# 打印
num = 1
while num < 10:
    print('*' * num)
    num += 1

while num > 0:
    print('*' * num)
    num -= 1

# 字符串可以遍历
word = 'Taco'
for char in word:
    print(char)

# range build in Function
for num in range(1, 10, 2):
    print(num)

for num in range(10, -1, -1):
    print(num)