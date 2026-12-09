from collections import deque


def chk(r, c):
    global result
    result += 1

    que.append((r, c))

    while que:
        row, col = que.popleft()
        for i in range(4):
            nr, nc = row + dr[i], col + dc[i]
            if nr == n:
                nr = 0
            if nc == m:
                nc = 0
            if nr == -1:
                nr = n - 1
            if nc == -1:
                nc = m - 1

            if maps[nr][nc] == 1 or visited[nr][nc]:
                continue

            visited[nr][nc] = True
            que.append((nr, nc))


n, m = map(int, input().split())
que = deque()
dr = [0, 0, 1, -1]
dc = [1, -1, 0, 0]
result = 0

maps = [list(map(int, input().split())) for i in range(n)]
visited = [[False for i in range(m)] for j in range(n)]

for i in range(n):
    for j in range(m):
        if maps[i][j] == 1 or visited[i][j]:
            continue
        visited[i][j] = True
        chk(i, j)

print(result)
