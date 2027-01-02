import sys

input = sys.stdin.readline

graph = [[-1 for i in range(8)] for j in range(8)]
points = list()

xs, ys = map(int, input().split())
xe, ye = map(int, input().split())

points.append((xs, ys))
points.append((xe, ye))

for i in range(3):
    x1, y1, x2, y2 = map(int, input().split())
    points.append((x1, y1))
    points.append((x2, y2))

for i in range(8):
    for j in range(8):
        if i == j:
            graph[i][j] = 0
        else:
            graph[i][j] = abs(points[i][0] - points[j][0]) + abs(
                points[i][1] - points[j][1]
            )
            if (
                i == 2
                and j == 3
                or i == 3
                and j == 2
                or i == 4
                and j == 5
                or i == 5
                and j == 4
                or i == 6
                and j == 7
                or i == 7
                and j == 6
            ):
                graph[i][j] = min(graph[i][j], 10)

for i in range(8):
    for j in range(8):
        for k in range(8):
            graph[j][k] = min(graph[j][k], graph[j][i] + graph[i][k])

print(graph[0][1])
