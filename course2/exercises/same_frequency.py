"""
same_frequency(551122,221515) # True
same_frequency(321142,3212215) # False
same_frequency(1212, 2211) # True
"""


def same_frequency(nums1, nums2):
    str1 = str(nums1)
    str2 = str(nums2)
    dic1 = {}
    for num_1 in str1:
        if num_1 in dic1:
            dic1[num_1] = dic1[num_1] + 1
        else:
            dic1[num_1] = 1
    
    dic2 = {}
    for num_2 in str2:
        if num_2 in dic2:
            dic2[num_2] = dic2[num_2] + 1
        else:
            dic2[num_2] = 1
    
    return sorted(dic1.keys()) == sorted(dic2.keys()) and sorted(dic1.values()) == sorted(dic2.values())


def same_frequency2(nums1, nums2):
    d1 = {letter: str(nums1).count(letter) for letter in str(nums1)}
    d2 = {letter: str(nums2).count(letter) for letter in str(nums2)}
    
    for key, value in d1.items():
        if key not in d2:
            return False
        elif value != d2[key]:
            return False
        
    return True


same_frequency2(551122, 221515)
