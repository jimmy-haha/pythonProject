"""
mode([2,4,1,2,3,3,4,4,5,4,4,6,4,6,7,4]) # 4
"""


# define mode below:

def mode(nums):
    dic = {}
    for num in nums:
        if not dic.get(num):
            dic[num] = 1
        else:
            dic[num] = dic[num] + 1
    
    for key, value in dic.items():
        if max(dic.values()) == value:
            return key


def mode2(nums):
    dic = {num: nums.count(num) for num in nums}
    
    max_count = max(dic.values())
    
    index = list(dic.values()).index(max_count)
    
    return list(dic.keys())[index]


print(mode2([2, 4, 1, 2, 3, 3, 4, 4, 5, 4, 4, 6, 4, 6, 7, 4]))
