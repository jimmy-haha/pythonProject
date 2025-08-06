'''
remove_every_other([1,2,3,4,5]) # [1,3,5]
remove_every_other([5,1,2,4,1]) # [5,2,1]
remove_every_other([1]) # [1]
'''


def remove_every_other(nums):
    
    # 最简单的方式
    # return nums[::2]
    
#     推到方式
    return [num for i, num in enumerate(nums) if i % 2 == 0]
