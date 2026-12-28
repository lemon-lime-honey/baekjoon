limit = int(input())
nums = [i + 1 for i in range(limit)]

while len(nums) != 1:
    nums = nums[1::2]

print(*nums)