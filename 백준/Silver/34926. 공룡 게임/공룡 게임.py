import heapq

n, k = map(int, input().split())
maps = input()
visited = [False for i in range(n + 1)]
hq = [-1]

while hq:
    now = -heapq.heappop(hq)
    visited[now] = True
    if now == n:
        break
    if now + k <= n and not visited[now + k] and maps[now + k - 1] == "_":
        heapq.heappush(hq, -(now + k))
    if now + 1 <= n and not visited[now + 1] and maps[now] == "_":
        heapq.heappush(hq, -(now + 1))

print("YES" if visited[n] else "NO")
