from sympy import symbols, sympify, Eq, solve, Float, Rational, lambdify
import numpy as np

"""
    find_graph_dots() finds all dots for drawing expression correctly on plotly's coordinate system
    
    expressio: str - expression in string format
    dot_range: tuple(x, y) - range for finding dots
    amount: int - amount of dots to draw
"""
def find_graph_dots(expression: str, dot_range: tuple, amount=1000):
    # Transfroming expression from str to sympy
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
    
    expressio: str - expression in string format
    dot_range: tuple(x, y) - range for finding dots
"""
def find_good_dots(expression: str, dot_range: tuple):
    pass