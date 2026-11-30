n = int(input())
heights = [int(input()) for i in range(n)]
left = [heights[0], 1]
right = [heights[-1], 1]

for i in range(n):
    if left[0] < heights[i]:
        left[1] += 1
    left[0] = max(left[0], heights[i])

for i in range(n - 1, -1, -1):
    if right[0] < heights[i]:
        right[1] += 1
    right[0] = max(right[0], heights[i])

print(left[1])
print(right[1])
