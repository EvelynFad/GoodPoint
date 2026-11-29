# GoodPoint - smart coordinate finder for drawing graphs by hand

An interactive one-page web application for plotting mathematical equations and finding "good" coordinate points (integer and simple fractional coordinates) for clean hand-drawing and function analysis.

### Quadratic function
![Quadratic function](screenshots/Quadratic_func.png)
### Rational function
![Rational function](screenshots/Rational_func.png)

## Features
* **Symbolic Equation Parsing**: Enter equations in natural algebraic form (e.g., *y = x**2, x**2 + y**2 = 25, y = 1/x, y = sin(x)*). The app automatically solves the equation for y across all real branches.
* **Domain-Aware Plotting**: Uses *sympy.calculus.util.continuous_domain* to detect real domains and discontinuities, splitting disconnected branches cleanly without false connecting lines across asymptotes or undefined intervals.
* **Three-Tier "Good Point" Detection**: Scans the visible coordinate range with a 0.25 step and classifies exact rational solutions into three precision levels:
    * Level 1 (Green): Integer coordinates
    * Level 2 (Blue): Half-integer coordinates (denominators in {1, 2})
    * Level 3 (Yellow): Quarter and third fractions (denominators in {3, 4})
* Interactive Coordinate Plane: Equal-aspect-ratio grid (1:1 scale) with major/minor grid lines, tabular point breakdowns, and color-coded markers.

## Tech Stack
Built with: *Python 3.14, Streamlit 1.67.0, SymPy 1.14.0, NumPy 2.5.5, Pandas 3.1.1, and Plotly 7.1.0*.

## Getting Started

1. Clone the repository:
```
git clone https://github.com/<your-username>/<repo-name>.git
cd <repo-name>
```
2. Install dependencies:

```
pip install streamlit plotly sympy numpy pandas
```
3. Run the application:

```
streamlit run app.py
```

## License
This project is licensed under the MIT License - see the LICENSE file for details.
