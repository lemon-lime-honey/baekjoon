def solve(num):
    prime = [True for i in range(int(1e6) + 1)]
    cnt = 0

    prime[0] = False
    prime[1] = False

    for i in range(2, int(1e3) + 1):
        if prime[i]:
            cnt += 1
            if cnt == num:
                print(i)
                return
            for j in range(2 * i, int(1e6) + 1, i):
                prime[j] = False

    for i in range(int(1e3) + 1, int(1e6) + 1):
        if prime[i]:
            cnt += 1
            if cnt == num:
                print(i)
                break


n = int(input())
solve(n)
