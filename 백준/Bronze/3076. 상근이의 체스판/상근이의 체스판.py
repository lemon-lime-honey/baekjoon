r, c = map(int, input().split())
a, b = map(int, input().split())

first = list()
second = list()

for i in range(a):
    line = ""
    for j in range(c):
        if j % 2 == 0:
            line += "X" * b
        else:
            line += "." * b
    first.append(line)

for i in range(a):
    line = ""
    for j in range(c):
        if j % 2 == 0:
            line += "." * b
        else:
            line += "X" * b
    second.append(line)

for i in range(r):
    if i % 2 == 0:
        print(*first, sep="\n")
    else:
        print(*second, sep="\n")
