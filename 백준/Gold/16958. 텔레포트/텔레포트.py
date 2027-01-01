import sys

input = sys.stdin.readline

n, t = map(int, input().split())

graph = [[int(1e9) for i in range(n + 1)] for j in range(n + 1)]
city_coord = [[0, 0] for i in range(n + 1)]
city_type = [0 for i in range(n + 1)]
special = list()
result = list()

for i in range(1, n + 1):
    s, x, y = map(int, input().split())
    city_coord[i] = [x, y]
    city_type[i] = s
    if s == 1:
        special.append(i)

for i in range(1, n + 1):
    for j in range(i, n + 1):
        graph[i][j] = abs(city_coord[i][0] - city_coord[j][0]) + abs(
            city_coord[i][1] - city_coord[j][1]
        )
        graph[j][i] = abs(city_coord[i][0] - city_coord[j][0]) + abs(
            city_coord[i][1] - city_coord[j][1]
        )

        if i != j and city_type[i] == city_type[j] == 1:
            graph[i][j] = min(t, graph[i][j])
            graph[j][i] = min(t, graph[j][i])

m = int(input())

for i in range(m):
    a, b = map(int, input().split())
    time = graph[a][b]

    if special:
        from_a_to_teleport = min(graph[a][s] for s in special)
        from_teleport_to_b = min(graph[s][b] for s in special)
        time = min(time, from_a_to_teleport + t + from_teleport_to_b)

    result.append(time)

print(*result, sep="\n")
