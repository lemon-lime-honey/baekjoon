a, b = map(int, input().split())
result = 0

if a % 2 == 0:
    result += 1
    a += 1
if b % 2:
    result += 1
    b -= 1

result += (b - a + 1) // 2

print(result)
