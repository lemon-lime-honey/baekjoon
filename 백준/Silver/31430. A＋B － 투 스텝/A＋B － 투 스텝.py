t = int(input())

match t:
    case 1:
        a, b = map(int, input().split())
        total = a + b

        answer = list()

        for i in range(13):
            answer.append(chr(ord("a") + (total % 26)))
            total //= 26

        print("".join(answer[::-1]))
    case 2:
        total = input()
        result = 0

        for i in range(13):
            result = result * 26 + (ord(total[i]) - ord("a"))

        print(result)
