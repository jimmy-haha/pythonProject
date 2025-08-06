"""
EXAMPLES:

==> 求对角线相加的和
==> 求对角线相加的和
==> 求对角线相加的和

list1 = [
  [ 1, 2 ],
  [ 3, 4 ]
]

sum_up_diagonals(list1) # 10

list2 = [
  [ 1, 2, 3 ],
  [ 4, 5, 6 ],
  [ 7, 8, 9 ]
]

sum_up_diagonals(list2) # 30

list3 = [
  [ 4, 1, 0 ],
  [ -1, -1, 0],
  [ 0, 0, 9]
]

sum_up_diagonals(list3) # 11

list4 = [
  [ 1,   2,  3,  4 ],
  [ 5,   6,  7,  8 ],
  [ 9,  10, 11, 12 ],
  [ 13, 14, 15, 16 ]
]

list4 = [
  [ 1,   2,  3,  4],
  [ 5,   6,  7,  8],
  [ 9,  10, 11, 12],
  [ 13, 14, 15, 16]
  [ 13, 14, 15, 16]
]

sum_up_diagonals(list4) # 68


list4 = [
  [ 1,   2,  3,  4 , 1],
  [ 5,   6,  7,  8 , 1],
  [ 9,  10, 11, 12 , 1],
  [ 13, 14, 15, 16 , 1]
  [ 13, 14, 15, 16 , 1]
]
"""


def sum_up_diagonals(list_list):
    sum1 = 0
    for i, nums in enumerate(list_list):
        sum1 += nums[i]
    
    sum2 = 0
    for i, nums in enumerate(list_list):
        sum2 += nums[len(nums) - 1 - i]
    
    return sum1 + sum2


list4 = [
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12],
    [13, 14, 15, 16]]

sum_up_diagonals(list4)


def sum_up_diagonals2(list_list):
    total = 0
    for i, nums in enumerate(list_list):
        total += nums[i]
        total += nums[-1 - i]
    
    return total


print(sum_up_diagonals2(list4))


def sum_up_diagonals(arr):
    total = 0
    
    for i, val in enumerate(arr):
        # 这里实际上是遍历了, 但是只取index, 用的还是arr二元数组
        total += arr[i][i]
        total += arr[i][-1 - i]
    return total
