"""
find_greater_numbers([1,2,3]) # 3
find_greater_numbers([6,1,2,7]) # 4
find_greater_numbers([5,4,3,2,1]) # 0
find_greater_numbers([]) # 0
"""


def find_greater_numbers(nums):
    times = 0
    for i, num in enumerate(nums):
        for j in range(i):
            if num > nums[j]:
                times += 1
    return times


print(find_greater_numbers([]))
