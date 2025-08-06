"""
primes = next_prime()
[next(primes) for i in range(25)]
# [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
  [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
"""


def next_prime():
    num: int = 2
    while True:
        if num != 2 and num % 2 == 0:
            num += 1
            continue
        if num != 3 and num % 3 == 0:
            num += 1
            continue
        if num != 5 and num % 5 == 0:
            num += 1
            continue
        if num != 7 and num % 7 == 0:
            num += 1
            continue
        yield num
        num += 1


def next_prime1():
    def is_prime(n):
        if n < 2: return False
        if n == 2: return True
        if n % 2 == 0: return False
        for i in range(3, int(n ** 0.5) + 1, 2):
            if n % i == 0:
                return False
        return True
    
    num = 2
    while True:
        if is_prime(num):
            yield num
        num += 1


primes = next_prime1()
print([next(primes) for i in range(25)])
