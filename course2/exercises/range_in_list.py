"""
range_in_list([1,2,3,4],0,2) #  6
range_in_list([1,2,3,4],0,3) # 10
range_in_list([1,2,3,4],1) #  9
range_in_list([1,2,3,4]) # 10
range_in_list([1,2,3,4],0,100) # 10
range_in_list([],0,1) # 0
"""


def range_in_list(nums, start=0, end=None):

    # end 为True 就选end, 为False, 就按nums[-1
    end = end or nums[-1]
    
    return sum(nums[start:end + 1])
