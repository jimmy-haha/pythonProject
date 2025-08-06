"""
find_the_duplicate([1,2,1,4,3,12]) # 1
find_the_duplicate([6,1,9,5,3,4,9]) # 9
find_the_duplicate([2,1,3,4]) # None
"""


def find_the_duplicate(nums):
    d = {num: nums.count(num) for num in nums}
    
    for key, value in d.items():
        if value > 1:
            return key
        
    return None
