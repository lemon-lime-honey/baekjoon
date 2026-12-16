answer = 0

for i in range(4):
    ipt = input().split()

    if ipt[0] == "Stair":
        answer += int(ipt[1]) * 17
    else:
        answer += int(ipt[1]) * 21

print(answer)
