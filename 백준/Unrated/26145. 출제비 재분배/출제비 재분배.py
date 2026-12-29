n, m = map(int, input().split())
result = list(map(int, input().split()))
result.extend([0 for i in range(m)])

for i in range(n):
    t = list(map(int, input().split()))
    for j in range(m + n):
        result[i] -= t[j]
        result[j] += t[j]

print(*result)