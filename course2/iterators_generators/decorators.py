# 返回一个fun
import time
from functools import wraps
from random import choice


def make_laugh_func():
    def get_laugh():
        l = choice(('HAHAHAHA', 'lol', 'tehehe'))
        return l
    
    return get_laugh


laugh = make_laugh_func()
print(laugh())


# Decorator 就是Functions
# Decorator wrap/enhance 其它Functions
# Decorator 本尊就是高阶函数的例子
# Decorator 有着自己的语法, 使用@

def be_polite(fn):
    def wrapper():
        print("What a pleasure to meet you!")
        fn()
        print("Have a great day!")
    
    return wrapper


def greet():
    print("My name is jiang")


# 手动调用的原理
polite_greet = be_polite(greet)
polite_greet()


# 自动注解方式调用原理
@be_polite
def rage():
    print("I hate you!")


# 先调用注解方法
rage()


# 现在要把greet和order的方法进行增强, 增强方式: 传入的任何字符串变成大写
def shout(fn):
    def wrapper(name):
        return fn(name).upper()
    
    return wrapper


@shout
def greet(name):
    return f'Hi, I am {name}'


# 原理: 返回wrapper, 调用wrapper, 传入name
wrapper = shout(greet)
print(wrapper("pan"))

# 直接用注解的方式
print(greet("jiang"))


# 但是有个问题: 目标方法 (greet) 如果接受两个参数呢? shout只接收一个参数, 此时咋整
# 但是有个问题: 目标方法 (greet) 如果接受两个参数呢? shout只接收一个参数, 此时咋整
# 但是有个问题: 目标方法 (greet) 如果接受两个参数呢? shout只接收一个参数, 此时咋整
def shout2(fn):
    def wrapper(*args, **kwargs):
        return fn(*args, **kwargs).upper()
    return wrapper


@shout2
def order(main, side, **kwargs):
    return f"Hi, I'd like the {main}, with a side of {side}, please."


print(order("burger", "fries", name='jiang'))


# 0 参数的lol方法怎么办?
@shout2
def lol():
    return "lol"


print(lol())


# decorator Function有丢失metadata的情况
# 例子:
def log_function_data(fn):
    
    def wrapper(*args, **kwargs):
        """I AM WRAPPER FUNCTION"""
        print(f"you are about to call {fn.__name__}")
        print(f"Here is the documentation: {fn.__doc__}")
        return fn(*args, **kwargs)
    return wrapper
    
    
@log_function_data
def add(x, y):
    """ADDS TWO NUMBERS TOGETHER..."""
    return x + y


print(add(20, 20))
print("输出wrapper", add.__name__)
print("输出I AM WRAPPER FUNCTION", add.__doc__)


def log_function_data_(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        """I AM WRAPPER FUNCTION"""
        print(f"you are about to call {fn.__name__}")
        print(f"Here is the documentation: {fn.__doc__}")
        return fn(*args, **kwargs)
    
    return wrapper


@log_function_data_
def add_(x, y):
    """ADDS TWO NUMBERS TOGETHER..."""
    return x + y


print(add_(20, 20))
print("输出add_", add_.__name__)
print("输出ADDS TWO NUMBERS TOGETHER...", add_.__doc__)


# 用装饰器增强, 来计算一个方法的执行时长

def speed_test(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = fn(*args, **kwargs)
        end_time = time.time()
        print(f"Time Elapsed: {end_time - start_time}")
        return result
    return wrapper


@speed_test
def sum_nums():
    return sum(x for x in range(90000000))


print(sum_nums())






















