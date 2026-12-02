a = input()
b = input()
result = list()

for letter in a:
    if letter in b:
        result.append(letter.lower())
    else:
        result.append(letter)

print("".join(result))
