from collections import deque

n = int(input())
deq = deque()

for i in range(n):
    command = input().split()

    match command[0]:
        case "1":
            deq.append((i, command[1]))
        case "2":
            deq.appendleft((i, command[1]))
        case "3":
            if not deq:
                continue
            if deq[0][0] < deq[-1][0]:
                deq.pop()
            else:
                deq.popleft()

print("".join([elem[1] for elem in deq]) if deq else 0)
