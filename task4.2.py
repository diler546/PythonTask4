place = int(input("Введите номер места: "))

if place >= 1 and place <= 54:

    if place <= 36:
        part = "в купе"
    else:
        part = "боковое"

    if place % 2 == 0:
        level = "верхнее"
    else:
        level = "нижнее"

    print(level, place, part)

else:
    print("Неверный номер места")