import sys

input = sys.stdin.readline


def union(p, q):
    p, q = find(p), find(q)
    if p == q:
        return
    if p < q:
        parent[q] = p
    else:
        parent[p] = q


def find(p):
    if parent[p] == p:
        return p
    parent[p] = find(parent[p])
    return parent[p]


v, e = map(int, input().split())
parent = [i for i in range(v + 1)]
degree = [0 for i in range(v + 1)]

for i in range(e):
    a, b = map(int, input().split())
    degree[a] += 1
    degree[b] += 1
    union(a, b)

chk = set()

for i in range(1, v + 1):
    chk.add(find(i))

odd = 0

for i in range(1, v + 1):
    if degree[i] % 2 == 1:
        odd += 1

if len(chk) == 1 and (odd == 0 or odd == 2):
    print("YES")
else:
    print("NO")
