flour, chocolate, egg, butter = map(int, input().split())
sf, sc, se, sb = map(int, input().split())
q = int(input())

cookie = 0

while q:
    command, amount = map(int, input().split())
    match command:
        case 1:
            if (
                flour >= sf * amount
                and chocolate >= sc * amount
                and egg >= se * amount
                and butter >= sb * amount
            ):
                flour -= sf * amount
                chocolate -= sc * amount
                egg -= se * amount
                butter -= sb * amount
                cookie += amount
                print(cookie)
            else:
                print("Hello, siumii")
        case 2:
            flour += amount
            print(flour)
        case 3:
            chocolate += amount
            print(chocolate)
        case 4:
            egg += amount
            print(egg)
        case 5:
            butter += amount
            print(butter)

    q -= 1
