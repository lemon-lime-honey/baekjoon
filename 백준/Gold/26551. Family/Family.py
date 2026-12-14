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


n = int(input())
parent = [i for i in range(2 * n)]
name = dict()

for i in range(n):
    ipt = input().split()
    if ipt[0] not in name:
        name[ipt[0]] = len(name)
    if ipt[2] not in name:
        name[ipt[2]] = len(name)
    union(name[ipt[0]], name[ipt[2]])

m = int(input())

for i in range(m):
    ipt = input().split()
    print("Related" if find(name[ipt[0]]) == find(name[ipt[1]]) else "Not Related")
