ipt = input().split()

match ipt[1]:
    case "miss":
        print(0)
    case "bad":
        print(int(ipt[0]) * 200)
    case "cool":
        print(int(ipt[0]) * 400)
    case "great":
        print(int(ipt[0]) * 600)
    case "perfect":
        print(int(ipt[0]) * 1000)
