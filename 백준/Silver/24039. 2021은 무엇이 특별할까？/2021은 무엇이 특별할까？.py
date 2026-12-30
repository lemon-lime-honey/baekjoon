prime = [True for i in range(int(1e6) + 1)]
nums = list()

prime[0] = False
prime[1] = False

for i in range(2, int(1e3) + 1):
    if prime[i]:
        nums.append(i)
        for j in range(2 * i, int(1e6) + 1, i):
            prime[j] = False

n = int(input())

for i in range(1, len(nums) - 1):
    if nums[i - 1] * nums[i] > n:
        print(nums[i - 1] * nums[i])
        break
