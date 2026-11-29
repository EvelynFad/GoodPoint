# Modules
from sympy import symbols, sympify, Eq, solve, Rational, lambdify, S, Interval
from sympy.calculus.util import continuous_domain
import numpy as np


"""
    Converts a SymPy Rational to a clean int or rounded decimal float.
"""
def _to_decimal(rat_val: Rational, decimals: int = 2):
    if rat_val.q == 1:
        return int(rat_val)
    return round(float(rat_val), decimals)


"""
    _solve_for_y() parses equation string and solves it for y

    expression: str - expression in string format
"""
def _solve_for_y(expression: str):
    if "=" not in expression:
        raise ValueError("Expression must contain '='")

    # Transforming expression from str to sympy
    x, y = symbols("x y")
    left_str, right_str = expression.split("=", 1)

    if not left_str.strip() or not right_str.strip():
        raise ValueError("Both sides of the equation must be non-empty")

    expr_left = sympify(left_str)
    expr_right = sympify(right_str)

    # Finding clean expressions for y
    solutions = solve(Eq(expr_left, expr_right), y)

    if not solutions:
        raise ValueError("Could not solve the equation for y")

    return x, solutions


"""
    _extract_intervals() converts a SymPy domain set into a list of (start, end, left_open, right_open) tuples
"""
def _extract_intervals(domain_set):
    if domain_set is S.EmptySet:
        return []

    raw_intervals = list(domain_set.args) if domain_set.is_Union else [domain_set]
    intervals = []

    for item in raw_intervals:
        if isinstance(item, Interval):
            intervals.append((item.start, item.end, item.left_open, item.right_open))
        elif getattr(item, "is_FiniteSet", False):
            for pt in item:
                if pt.is_real and pt.is_finite:
                    intervals.append((pt, pt, False, False))

    return intervals


"""
    _sample_interval() creates x and y arrays inside a single domain interval with safe boundary offsets
"""
def _sample_interval(x_sym, y_expr, start, end, left_open: bool, right_open: bool, points_count: int):
    # Converting interval bounds to floats
    low = float(start.evalf()) if start.is_finite else -np.inf
    high = float(end.evalf()) if end.is_finite else np.inf

    if low > high:
        return np.array([]), np.array([])

    # Applying small offset near open boundaries or singularities
    span = high - low if np.isfinite(high - low) else 20.0
    eps = max(min(span * 1e-4, 1e-3), 1e-6)

    if left_open and np.isfinite(low):
        low = low + eps
    if right_open and np.isfinite(high):
        high = high - eps

    if low > high:
        return np.array([]), np.array([])

    if low == high:
        xs = np.array([low], dtype=float)
    else:
        xs = np.linspace(low, high, max(points_count, 2))

    # Finding y values for current interval
    func = lambdify(x_sym, y_expr, modules="numpy")
    raw_y = func(xs)

    if np.isscalar(raw_y):
        ys = np.full_like(xs, float(raw_y), dtype=float)
    else:
        ys = np.asarray(raw_y, dtype=float)

    return xs, ys


"""
    find_graph_dots() finds all dots for drawing expression correctly on plotly's coordinate system

    expression: str - expression in string format
    dot_range: tuple(x, y) - range for finding dots
    amount: int - amount of dots to draw
"""
def find_graph_dots(expression: str, dot_range: tuple, amount: int = 1000):
    x, y_solutions = _solve_for_y(expression)
    visible_range = Interval(dot_range[0], dot_range[1])

    # Finding y values for each branch within domain
    branches = []
    for y_expr in y_solutions:
        domain = continuous_domain(y_expr, x, S.Reals).intersect(visible_range)
        intervals = _extract_intervals(domain)

        if not intervals:
            continue

        all_x = []
        all_y = []
        per_interval = max(amount // len(intervals), 50)

        for idx, (start, end, left_open, right_open) in enumerate(intervals):
            xs, ys = _sample_interval(x, y_expr, start, end, left_open, right_open, per_interval)
            if xs.size == 0:
                continue

            # Separating disconnected domain parts with NaN so plotly breaks the line
            if idx > 0 and all_x:
                all_x.append(np.array([np.nan]))
                all_y.append(np.array([np.nan]))

            all_x.append(xs)
            all_y.append(ys)

        if all_x:
            branches.append((np.concatenate(all_x), np.concatenate(all_y)))

    return branches


"""
    find_good_dots() finds all good dots for drawing expression

    expression: str - expression in string format
    dot_range: tuple(x, y) - range for finding dots
    step: float - step for checking x values
"""
def find_good_dots(expression: str, dot_range: tuple, step: float = 0.25):
    x, y_solutions = _solve_for_y(expression)

    # Precomputing real domain for each branch
    branch_domains = [
        (y_expr, continuous_domain(y_expr, x, S.Reals))
        for y_expr in y_solutions
    ]

    # Sets with good points
    level_1 = set()  # Integers
    level_2 = set()  # With 1/2
    level_3 = set()  # With 1/3 and 1/4

    steps_count = int(round((dot_range[1] - dot_range[0]) / step))
    for i in range(steps_count + 1):
        # Current x
        n = round(dot_range[0] + i * step, 10)
        if n > dot_range[1]:
            break

        n_rational = Rational(str(n))
        n_denom = n_rational.q
        x_dec = _to_decimal(n_rational)

        for y_expr, domain in branch_domains:
            # Checking if current x belongs to branch domain
            if not n_rational.is_real or not domain.contains(n_rational):
                continue

            # Finding y
            val = y_expr.subs(x, n_rational)
            if not getattr(val, "is_real", False) or not getattr(val, "is_finite", False):
                continue
            if not getattr(val, "is_rational", False):
                continue

            val_rational = Rational(val)
            val_denom = val_rational.q
            y_dec = _to_decimal(val_rational)

            if dot_range[0] <= y_dec <= dot_range[1]:
                if val_denom == 1 and n_denom == 1:
                    level_1.add((x_dec, int(val_rational)))
                elif val_denom == 2 and n_denom in (1, 2):
                    level_2.add((x_dec, y_dec))
                elif val_denom in (3, 4) or n_denom in (3, 4):
                    level_3.add((x_dec, y_dec))

    return sorted(level_1), sorted(level_2), sorted(level_3)
