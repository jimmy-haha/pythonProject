# 写一个Function, 输入一个输, 返回星期几
# 写一个Function, 输入一个输, 返回星期几
# 写一个Function, 输入一个输, 返回星期几
# 可以用dict来做
def return_day(num):
    days = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
    try:
        return days[num - 1]
    except IndexError as e:
        return None


print("return_day:", return_day(1))

print("hello world".find('l'))


# 写一个Function, last_element, 接收一个list, 返回这个list的最后一个元素
# 写一个Function, last_element, 接收一个list, 返回这个list的最后一个元素
# 写一个Function, last_element, 接收一个list, 返回这个list的最后一个元素
def last_element(l):
    if l:
        return l[-1]
    
    return None


print("last_element:", last_element([1, 2, 3]))
print("last_element:", last_element([]))


# 計算字符串里面有几个Given字符
# 計算字符串里面有几个Given字符
# 計算字符串里面有几个Given字符
def single_letter_count(str, letter):
    return str.lower().count(letter)


print(single_letter_count("Hello World", "h"))  # 1
print(single_letter_count("Hello World", "z"))  # 0
print(single_letter_count("HelLo World", "l"))  # 3


# 返回一个dict, key是输入的char, value是char的个数
# 返回一个dict, key是输入的char, value是char的个数
# 返回一个dict, key是输入的char, value是char的个数
def multiple_letter_count(words):
    return {letter: words.count(letter) for letter in words}


print(multiple_letter_count("awesome, hell world, "))


# is_palindrome
# is_palindrome
# is_palindrome
def is_palindrome(words):
    stripped = words.lower().replace(' ', '').strip()
    return stripped == stripped[::-1]  # 不写start, stop 表示从头开始, -1表示从反向开始


print(is_palindrome('testing'))  # False
print(is_palindrome('tacocat'))  # True
print(is_palindrome('hannah'))  # True
print(is_palindrome('robert'))  # False
print(is_palindrome('amanaplanacanalpanama'))  # True


# 计算一个list中某个元素的个数
# 计算一个list中某个元素的个数
# 计算一个list中某个元素的个数
def frequency(collection, element):
    return collection.count(element)


print(frequency([1, 2, 3, 4, 4, 4], 4))
print(frequency([True, False, True, True], False))


# 把一个list中的falsey的元素过滤掉
# 把一个list中的falsey的元素过滤掉
# 把一个list中的falsey的元素过滤掉
def compact(collection):
    return [value for value in collection if value]


print(compact([0, 1, 2, "", [], False, {}, None, "All done"]))  # [1,2, "All done"])


# 实现一个list的intersection功能, 传入两个list
# 实现一个list的intersection功能, 传入两个list
# 实现一个list的intersection功能, 传入两个list
def intersection(list1, list2):
    intersect = []
    for num in list1:
        if num in list2:
            intersect.append(num)
            
    # [element for element in list1 if element in list2]
    
    return intersect


print(intersection([1, 2, 3], [2, 3, 4]))


# partition: 将一个num list 分成even list 和 odd list返回回来
# partition: 将一个num list 分成even list 和 odd list返回回来
# partition: 将一个num list 分成even list 和 odd list返回回来
def is_even(num):
    return num % 2 == 0


def partition(nums, callback):

    return [[num for num in nums if callback(num)], [num for num in nums if not callback(num)]]


print("partition", partition([1, 2, 3, 4], is_even))  # [[2,4],[1,3]])
