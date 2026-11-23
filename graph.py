from sympy import symbols, sympify, Eq, solve, Rational, lambdify
import numpy as np


"""
    Converts a SymPy Rational to a clean int or rounded decimal float.
"""
def _to_decimal(rat_val: Rational, decimals: int = 2):
    if rat_val.q == 1:
        return int(rat_val)
    return round(float(rat_val), decimals)


"""
    find_graph_dots() finds all dots for drawing expression correctly on plotly's coordinate system

    expression: str - expression in string format
    dot_range: tuple(x, y) - range for finding dots
    amount: int - amount of dots to draw
"""


def find_graph_dots(expression: str, dot_range: tuple, amount=1000):
    # Transforming expression from str to sympy
    x, y = symbols('x y')
    left, right = expression.split("=")
    expr_left = sympify(left)
    expr_right = sympify(right)
    equation = Eq(expr_left, expr_right)

    # Finding clean expression for y
    y_expr = solve(equation, y)[0]

    # Function for fast dot finding
    func = lambdify(x, y_expr, modules='numpy')

    # Creating values for x
    values_x = np.linspace(dot_range[0], dot_range[1], amount)

    # Finding y values
    values_y = func(values_x)

    return values_x, values_y


"""
    find_good_dots() finds all good dots for drawing expression

    expression: str - expression in string format
    dot_range: tuple(x, y) - range for finding dots
"""


def find_good_dots(expression: str, dot_range: tuple, step=0.25):
    # Transforming expression from str to sympy
    x, y = symbols('x y')
    left, right = expression.split("=")
    expr_left = sympify(left)
    expr_right = sympify(right)
    equation = Eq(expr_left, expr_right)

    y_solutions = solve(equation, y)
    if not y_solutions:
        return [], [], []
    y_expr = y_solutions[0]

    # Lists with good points
    level_1 = []  # Integers
    level_2 = []  # With 1/2
    level_3 = []  # With 1/3 and 1/4

    steps_count = int(round((dot_range[1] - dot_range[0]) / step))
    for i in range(steps_count + 1):
        # Current x
        n = float(dot_range[0] + i * step)
        if n > dot_range[1]:
            break

        # Finding y
        val = y_expr.subs(x, Rational(str(n)))
        if not val.is_real or not val.is_finite:
            continue

        val_rational = Rational(val)
        n_rational = Rational(str(n))
        val_denom = val_rational.q
        n_denom = n_rational.q

        x_dec = _to_decimal(n_rational)
        y_dec = _to_decimal(val_rational)

        if y_dec >= dot_range[0] and y_dec <= dot_range[1]:
            if val_denom == 1 and n_denom == 1:
                level_1.append((x_dec, int(val_rational)))
            elif val_denom == 2:
                level_2.append((x_dec, y_dec))
            elif val_denom in (3, 4):
                level_3.append((x_dec, y_dec))

    return level_1, level_2, level_3
