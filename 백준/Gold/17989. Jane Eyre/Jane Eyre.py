import heapq
import sys

input = sys.stdin.readline

n, m, k = map(int, input().split())
que = list()
present = list()
minute = 0

heapq.heappush(que, ("Jane Eyre", int(k)))

for i in range(n):
    ipt = input().split('"')
    heapq.heappush(que, (ipt[1], int(ipt[2])))

for j in range(m):
    ipt = input().split('"')
    heapq.heappush(present, (int(ipt[0]), ipt[1], int(ipt[2])))

while que:
    while present and present[0][0] <= minute:
        heapq.heappush(que, (present[0][1], present[0][2]))
        heapq.heappop(present)
    if que[0][0] == "Jane Eyre" and que[0][1] == k:
        minute += k
        break
    minute += que[0][1]
    heapq.heappop(que)

print(minute)
