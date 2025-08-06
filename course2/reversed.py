nums = [12, 4, 53, 49, 34]
print(list(reversed(nums)))

# 倒序循环一个字符串, 一个list
for num in reversed(nums):
    print(num)
    
string = ''
for char in reversed('hello world'):
    string += char
print(string)
    

string = ''
for char in 'pan'[::-1]:
    string += char
print(f'{string}')


print('一步到位', 'pan'[::-1])
for x in reversed(range(0, 10)):
    print(x)
    

