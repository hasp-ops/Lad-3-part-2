import math

figure = input("Введите фигуру (треугольник / прямоугольник / круг): ")
figure = figure.strip().lower()

if figure == "прямоугольник":
    try:
        a = float(input("Введите сторону a: "))
        b = float(input("Введите сторону b: "))

        if a <= 0 or b <= 0:
            print("Ошибка: значение должно быть положительным числом.")
        else:
            s = a * b
            print(f"Площадь прямоугольника равна {s:.2f}")

    except ValueError:
        print("Ошибка: нужно ввести число.")

elif figure == "круг":
    try:
        r = float(input("Введите радиус: "))

        if r <= 0:
            print("Ошибка: значение должно быть положительным числом.")
        else:
            s = math.pi * r ** 2
            print(f"Площадь круга с радиусом {r} равна {s:.2f}")

    except ValueError:
        print("Ошибка: нужно ввести число.")

elif figure == "треугольник":
    way = input("Способ расчёта (1 — основание и высота, 2 — три стороны): ")

    if way == "1":
        try:
            a = float(input("Введите основание: "))
            h = float(input("Введите высоту: "))

            if a <= 0 or h <= 0:
                print("Ошибка: значение должно быть положительным числом.")
            else:
                s = a * h / 2
                print(f"Площадь треугольника равна {s:.2f}")

        except ValueError:
            print("Ошибка: нужно ввести число.")

    elif way == "2":
        try:
            sides = input("Введите стороны через пробел: ").split()

            if len(sides) != 3:
                print("Ошибка: нужно ввести три стороны.")
            else:
                a = float(sides[0])
                b = float(sides[1])
                c = float(sides[2])

                if a <= 0 or b <= 0 or c <= 0:
                    print("Ошибка: значение должно быть положительным числом.")

                elif a + b <= c or a + c <= b or b + c <= a:
                    print("Ошибка: треугольник с такими сторонами не существует.")

                else:
                    p = (a + b + c) / 2
                    s = math.sqrt(p * (p - a) * (p - b) * (p - c))
                    print(f"Площадь треугольника равна {s:.2f}")

        except ValueError:
            print("Ошибка: нужно ввести числа.")

    else:
        print("Ошибка: выберите способ 1 или 2.")

else:
    print("Ошибка: неизвестная фигура.")