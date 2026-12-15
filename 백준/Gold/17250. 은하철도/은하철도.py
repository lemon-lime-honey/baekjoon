import sys

input = sys.stdin.readline


def union(p, q):
    p, q = find(p), find(q)
    if p == q:
        return False
    if p < q:
        galaxy[q] = p
        planets[p] += planets[q]
    else:
        galaxy[p] = q
        planets[q] += planets[p]
    return True


def find(p):
    while galaxy[p] != p:
        galaxy[p] = galaxy[galaxy[p]]
        p = galaxy[p]
    return p


n, m = map(int, input().split())
galaxy = [i for i in range(n + 1)]
planets = [0]

for i in range(n):
    planets.append(int(input()))

for i in range(m):
    p, q = map(int, input().split())
    union(p, q)
    print(planets[find(p)])
