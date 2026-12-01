t = int(input())

for i in range(t):
    n = int(input())
    score = [0, 0]

    for j in range(n):
        first, second = input().split()
        if first == second:
            continue
        match first:
            case "R":
                if second == "P":
                    score[1] += 1
                else:
                    score[0] += 1
            case "P":
                if second == "R":
                    score[0] += 1
                else:
                    score[1] += 1
            case "S":
                if second == "R":
                    score[1] += 1
                else:
                    score[0] += 1

    if score[0] == score[1]:
        print("TIE")
    elif score[0] > score[1]:
        print("Player 1")
    else:
        print("Player 2")
