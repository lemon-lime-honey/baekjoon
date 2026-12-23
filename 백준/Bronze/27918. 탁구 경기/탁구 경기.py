x, y = 0, 0

n = int(input())

for i in range(n):
    ipt = input()
    if abs(x - y) >= 2:
        continue
    match ipt:
        case "D":
            x += 1
        case "P":
            y += 1

print(f"{x}:{y}")