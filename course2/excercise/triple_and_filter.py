# define a function triple_and_filter
# 1. filter out every number that is not evenly divisible by 4
# 2. return a new list where every remaining number is tripled
def triple_and_filter(numbers):
    return list(map(lambda num: num * 3, filter(lambda num: num % 4 == 0, numbers)))


print(triple_and_filter([6, 8, 10, 12]))
