ll = list(range(1, 10, 2))
print(ll)

score = 100


def double_score():
    score = 1 * 2
    print(score)


double_score()
print(score)


# 函数内部的 temperature = 90 创建了一个新的局部变量
# 这个局部变量与全局的 temperature 是完全不同的两个变量
temperature = 78


def get_weather():
    global temperature
    temperature = 90


get_weather()
print(temperature)


# local scope
# those rules of local scope don't apply to a loop or don't apply to a conditional, but they apply to functions
for char in 'OCTOPUS':
    color = 'magenta'
    # print(char)

if True:
    animal = 'Osprey'
print('after loop', color)
print('after conditional', animal)


# 创建新作用域的：
#
# 函数 (def)
# 类 (class)
# 列表推导式/生成器表达式
# lambda表达式
# 模块 (每个.py文件)
#
# 不创建新作用域的：
#
# if/elif/else
# for/while循环
# try/except/finally
# with语句

# 全局作用域
global_var = "全局"


def function():
    # 函数作用域（新的作用域）
    function_var = "函数"
    
    while True:
        # 仍然在函数作用域内（不是新作用域）
        function_var = "被覆盖"  # 覆盖上面的function_var
        loop_var = "循环"
        # global_var = "被覆盖了"  # while不创建新的作用域, 仍然在函数的作用域内, 这里只是定义了一个新的变量 global_var
        break
    
    print("function_var", function_var)  # "被覆盖"
    print("loop_var", loop_var)  # "循环"（可以访问）
    print("global_var", global_var)


function()
print(global_var)  # "全局"（没有被覆盖）



# named/keyword arguments
def get_total(price, qty=1, tax=0.2, discount=0.0):
    subtotal = price * qty * (1 - discount)
    print(subtotal * (1 + tax))


get_total(9.75, 5, 0.01, 0.5)
get_total(price=9.75, qty=5, tax=0.01, discount=0.5)
get_total(discount=0.5, price=9.75, qty=5, tax=0.01)
# if you want to use a mixed of positional and keyword arguments,
# you need to make sure the keyword arguments come second
get_total(9.75, 5, discount=0.5)

# 总结就是方法定义 + 方
# default come last.
def greet(msg, person='stranger'):
    print(f'{msg} {person}')


greet('你好')


def laugh():
    print('HA' * 20)


laugh()


def slugify(phrase, sep='|'):
    return phrase.lower().strip().replace(' ', sep)


print(slugify('Hello world I LOVE YOU   '))


def count_vowels(phrase):
    count = 0
    vowels = 'aeiou'
    for char in phrase:
        if char in vowels:
            count += 1

    return count


print(count_vowels('pineapple'))


