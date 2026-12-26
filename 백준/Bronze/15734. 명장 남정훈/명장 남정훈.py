l, r, a = map(int, input().split())
result = l + r + a

l, r = min(l, r), max(l, r)

if l == r:
    if a % 2 == 1:
        result -= 1
else:
    if a < r - l:
        result -= abs(a - (r - l))
    elif a > r - l:
        a -= r - l
        if a % 2 == 1:
            result -= 1

print(result)
