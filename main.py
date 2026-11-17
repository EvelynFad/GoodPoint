from sympy import symbols, sympify, Eq, solve, Float, Rational
import numpy as np

# Установка x и y как переменных для уравнений
x, y = symbols('x y')

# Ввод уравнения
user_input = input("Введите уравнение:")
left, right = user_input.split("=")         # Раздел на две части
# Приведение к формату для sympy
expr_left = sympify(left)
expr_right = sympify(right)
# Создание уравнения
equation = Eq(expr_left, expr_right)

# Решения уравнения относительно y
print(solve(equation, y))

left_border, right_border = (-10, 10)
step = 0.25
level_1 = []        # Целые точки
level_2 = []        # Точки с 1/2
level_3 = []        # Точки с 1/3 и 1/4
for n in np.arange(left_border, right_border, step):
    result = equation.subs({x: n}).rhs
    result_rational_num = Rational(str(result))
    rational = str(Rational(str(result))).split("/")
    if len(rational) == 1:
        level_1.append((float(n), int(result)))
    else:
        if rational[1] == "2":
            level_2.append((float(n), result_rational_num))
        elif rational[1] == "3" or rational[1] == "4":
            level_3.append((float(n), result_rational_num))
    #print(result)

#print(type(result))
#print(str(Rational(str("1.2"))).split("/"))

print("LEVEL 1:")
print(level_1)
print("LEVEL 2:")
print(level_2)
print("LEVEL 3:")
print(level_3)
