# only ints
# only ints
# only ints
import time
from functools import wraps


def only_ints(fn):
    
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if all(isinstance(x, int) for x in args):
            return fn(*args, **kwargs)
        else:
            return "Please only invoke with integers."
        
    return wrapper


# ensure authorized
# ensure authorized
# ensure authorized

def ensure_authorized(fn):
    
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if kwargs.get('role') == 'admin':
            return fn(*args, **kwargs)
        else:
            return "Unauthorized"
        
    return wrapper


# 注解上带参数
# 注解上带参数
# 注解上带参数
def enforce(*types):
    def inner(fn):
        def wrapper(*args, **kwargs):
            new_args = []
            for (a, t) in zip(args, types):
                new_args.append(t(a))
            return fn(*new_args, **kwargs)
        return wrapper
    return inner


@enforce(list, int)
def repeat_msg(msg, times):
    for time in range(times):
        print(msg)
        

repeat_msg("hello", "4")


# 装饰器实现延时加载
# 装饰器实现延时加载
# 装饰器实现延时加载
def delay(seconds):
    def inner(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            print(f"Waiting {seconds}s before running {fn.__name__}")
            time.sleep(seconds)
            return fn(*args, **kwargs)
        return wrapper
    return inner


@delay(3)
def say_hi():
    return "hi"


print(say_hi())



























    
    
        

