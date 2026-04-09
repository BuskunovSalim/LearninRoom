raw_x = input("Введите первое число: ").strip()
operation_calculate = input("Введите операцию: ").strip()
raw_y = input("Введите второе число: ").strip()

if (
    len(raw_x) == 0 or
    not raw_x.replace(".", "").isdigit() or
    raw_x.count(".") > 1
):
    print("Невалидное значение первого числа.")
elif (
    len(raw_y) == 0 or
    not raw_y.replace(".", "").isdigit() or
    raw_y.count(".") > 1
):
    print("Невалидное значение второго числа.")
elif (
    operation_calculate not in ("*", "+", "/", "-", "//", "%", "sqrt")
):
    print("Невалидный оператор.")
else:
    x = float(raw_x)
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
