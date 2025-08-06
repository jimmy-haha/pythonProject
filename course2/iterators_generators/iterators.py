# iterator: 一个可以遍历的对象, 有next方法
# iterable: 可以返回一个iterator, 用iter()方法

# "Hello" 是一个iterable
# i = iter("Hello") 返回一个iterator

# 重点: list和String都不是iterator, 他们需要调用iter()返回一个iterator
# 写一个自己的for loop, 然后传递回调函数
import time


def my_for(iterable, func):
    iterator = iter(iterable)
    
    while True:
        try:
            thing = next(iterator)
        except StopIteration:
            break
        else:
            func(thing)


def square(num):
    print(num * num)


my_for('hello', print)
my_for([1, 2, 3, 4], square)


# generators
# generators
# generators
# 所有的generator都是iterator
# generator用yield返回值, 普通的Function用return返回值
def count_up_to(high):
    count = 1
    while count <= high:
        yield count
        count += 1


gen = count_up_to(10)
print("这里手动调用一次, 下面的for会从2开始打印, 这就是generator跟普通的Function不同之处, 可以多次调用并记住上一次的状态", next(gen))
print(f"for 调用")
for num in gen:
    print(num)


# print("这里报错了, for循环会手动catch住, 而generator会报错 StopIteration", next(gen))


# 定义一个generator,返回每一天
def week():
    days = [
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
        "Saturday",
        "Sunday"
    ]
    for day in days:
        yield day


generator = week()
print(next(generator))
print(next(generator))
print(next(generator))
# 紧接着上面输出
for day in generator:
    print("for 循环紧接着上面输出", day)


def yes_or_no():
    value = 'yes'
    
    while True:
        yield value
        if value == 'yes':
            value = 'no'
        else:
            value = 'yes'


# 上下两个方法相同
def yes_no():
    answer = 'yes'
    
    while True:
        yield answer
        answer = 'no' if answer == 'yes' else 'yes'


no = yes_or_no()
print(next(no))
print(next(no))
print(next(no))
print(next(no))
print(next(no))


# writing a beat 从1,2,3,4中返回一个一个数, 无限循环
# writing a beat 从1,2,3,4中返回一个一个数, 无限循环
# writing a beat 从1,2,3,4中返回一个一个数, 无限循环
def current_beat():
    nums = [1, 2, 3, 4]
    i = 0
    while True:
        if i >= len(nums):
            i = 0
        yield nums[i]
        i += 1


beat = current_beat()
print(next(beat))
print(next(beat))
print(next(beat))
print(next(beat))
print(next(beat))


# kombucha_song = make_song(5, "kombucha")
# next(kombucha_song) # '5 bottles of kombucha on the wall.'
# next(kombucha_song) # '4 bottles of kombucha on the wall.'
# next(kombucha_song) # '3 bottles of kombucha on the wall.'
# next(kombucha_song) # '2 bottles of kombucha on the wall.'
# next(kombucha_song) # 'Only 1 bottle of kombucha left!'
# next(kombucha_song) # 'No more kombucha!'
# next(kombucha_song) # StopIteration
def make_song(count=99, beverage='soda'):
    while True:
        if count == 1:
            yield f"Only 1 bottle of {beverage} left!"
        elif count == 0:
            yield f"No more {beverage}!"
        elif count < 0:
            raise StopIteration()
        else:
            yield f"{count} bottles of {beverage} on the wall."
        count -= 1


song = make_song(10, 'coco cola')
print(next(song))
print(next(song))
print(next(song))
print(next(song))
print(next(song))
print(next(song))
print(next(song))
print(next(song))
print(next(song))
print(next(song))
print(next(song))


# print(next(song))


# evens = get_multiples(2, 3)
# next(evens) # 2
# next(evens) # 4
# next(evens) # 6
# next(evens) # StopIteration
def get_multiples(number=1, count=10):
    nums = range(1, count + 1)
    
    for num1 in nums:
        yield num1 * number


multiples = get_multiples(2, 30)
print(next(multiples))
print(next(multiples))
print(next(multiples))
print(next(multiples))
# print(next(multiples))


'''
sevens = get_unlimited_multiples(7)
[next(sevens) for i in range(15)]
# [7, 14, 21, 28, 35, 42, 49, 56, 63, 70, 77, 84, 91, 98, 105]

ones = get_unlimited_multiples()
[next(ones) for i in range(20)]
# [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
'''


def get_unlimited_multiples(number=1):
    count = 1
    while True:
        yield count * number
        count += 1


gen = get_unlimited_multiples(7)


# 对比list comprehension 和 generator的效率
# 对比list comprehension 和 generator的效率
# 对比list comprehension 和 generator的效率
start_time = time.time()
print(sum(n for n in range(100000000)))
gen_time = time.time() - start_time

start_time = time.time()
print(sum([n for n in range(100000000)]))
list_time = time.time() - start_time
print(f'gen_time is {gen_time}')
print(f'list_time is {list_time}')



