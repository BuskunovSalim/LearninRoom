raw_x = input("Введите первое число: ").strip()
raw_y = input("Введите второе число: ").strip()

# Проверка на валидность
# Строки должны состоять из не более 1 точки и хотя бы из 1 цифры.
if ...:
    print("Невалидное значение первого числа.")
elif ...:
    print("Невалидное значение второго числа.")
else:
    x = float(raw_x)
    operation_calculate = input("Введите операцию: ").strip()
    y = float(raw_y)
    if len(operation_calculate) == 0:
        print("Оператор не был введён.")
    else:
        if operation_calculate == "*":
            result = x * y
            print(result)
        elif operation_calculate == "+":
            result = x + y
            print(result)
        elif operation_calculate == "/":
            if y == 0:
                print("На ноль делить нельзя")
            else:
                result = x / y
                print(result)
        elif operation_calculate == "-":
            result = x - y
            print(result)
        elif operation_calculate == "^" or operation_calculate == "**":
            result = x ** y
            print(result)
        elif operation_calculate == "//":
            if y == 0:
                print("На ноль делить нельзя")
            else:
                result = x // y
                print(result)
        elif operation_calculate == "%":
            if y == 0:
                print("На ноль делить нельзя")
            else:
                result = x % y
                print(result)
        elif operation_calculate == "sqrt":
            if y == 0:
                print("Нельзя брать корень нулевой степени.")
            else:
                z = 1 / y
                result = x ** z
                print(result)
        else:
            print("Неподдерживаемая команда.")

# # Пример списка.
#
# # Взаимодействие с консолью.
# input()
# print()
#
# # Преобразование типов.
# float()
# int()
# str()
# bool()
#
# x = "*"
# y = (x == "" or 100 < 10)
# print(y)

# Операции со строками.


# Коллекции данных.


