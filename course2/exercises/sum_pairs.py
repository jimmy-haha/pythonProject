'''
sum_pairs([4,2,10,5,1], 6) # [4,2]
sum_pairs([11,20,4,2,1,5], 100) # []
'''


def sum_pairs(nums, number):
    
    seen = []
    
    for num in nums:
        complement = number - num
        
        if complement in seen:
            return [complement, num]
        
        seen.append(num)
        
    return []
