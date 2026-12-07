import heapq

n = int(input())
costs = list()
target = 0
result = 0


for i in range(n):
    ipt = input().split()
    heapq.heappush(costs, -int(ipt[1]))
    if ipt[0] == "jinju":
        target = -int(ipt[1])

while costs:
    if costs[0] < target:
        result += 1
    else:
        break
    heapq.heappop(costs)

print(-target)
print(result)
