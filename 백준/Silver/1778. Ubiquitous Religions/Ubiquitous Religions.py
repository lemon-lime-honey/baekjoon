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


idx = 1

while True:
    n, m = map(int, input().split())
    if n == m == 0:
        break

    parent = [i for i in range(n + 1)]

    for i in range(m):
        j, k = map(int, input().split())
        union(j, k)

    result = set()

    for i in range(1, n + 1):
        result.add(find(i))

    print(f"Case {idx}: {len(result)}")

    idx += 1
