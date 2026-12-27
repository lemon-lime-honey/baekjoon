from math import factorial

answer = list()

while True:
    n = int(input())
    if n == 0:
        break

    result = 0
    idx = 1

    while n:
        result += (n % 10) * factorial(idx)
        n //= 10
        idx += 1

    answer.append(result)

print(*answer, sep="\n")
