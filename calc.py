print("--- Мой умный калькулятор ---")

while True:  # Бесконечный цикл
    num1 = float(input("\nВведите первое число: "))
    action = input("Введите действие (+, -, *, /): ")
    num2 = float(input("Введите второе число: "))

    if action == "+":
        result = num1 + num2
    elif action == "-":
        result = num1 - num2
    elif action == "*":
        result = num1 * num2
    elif action == "/":
        if num2 == 0:
            result = "Ошибка! На ноль делить нельзя."
        else:
            result = num1 / num2
    else:
        result = "Неизвестное действие."

    print(f"Результат: {result}")

    # Спрашиваем, хочет ли пользователь продолжить
    again = input("Посчитать ещё раз? (да/нет): ")
    if again.lower() != "да":
        print("До свидания!")
        break  # Выходим из цикла
