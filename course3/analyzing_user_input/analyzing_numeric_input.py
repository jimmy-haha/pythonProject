input_content = input("Enter a series of numbers separated by spaces: \n")
nums = [int(num) for num in input_content.split()]

group_nums = {}
for num in nums:
    if num not in group_nums:
        group_nums[num] = 1
    else:
        group_nums[num] = group_nums[num] + 1

print(f"Number Analysis Results: {input_content}")
print(f"-" * 20)
print(f"Total Numbers: {len(nums)}")
print(f"Sum of Numbers: {sum(nums)}")
print(f"Range of Numbers: {max(nums) - min(nums)}")
print(f"Most frequent Numbers: {[key for key, value in group_nums.items() if value == max(group_nums.values())]}")
print(f"Average Number: {sum(nums) / len(nums)}")
