ipt = input()
stack = list()

for letter in ipt:
    if letter.isdigit():
        stack.append(int(letter))
    else:
        a, b = stack.pop(), stack.pop()

        match letter:
            case "+":
                stack.append(b + a)
            case "-":
                stack.append(b - a)
            case "*":
                stack.append(b * a)
            case "/":
                stack.append(int(b / a))

print(stack[0])
