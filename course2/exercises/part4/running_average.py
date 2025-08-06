"""
rAvg = running_average()
rAvg(10) # 10.0
rAvg(11) # 10.5
rAvg(12) # 11

rAvg2 = running_average()
rAvg2(1) # 1
rAvg2(3) # 2
"""


def running_average():
    nums = []
    
    def gen(num):
        nums.append(num)
        return float(sum(nums) / len(nums))
    
    return gen


gen1 = running_average()
print(gen1(10))
print(gen1(11))
print(gen1(12))
