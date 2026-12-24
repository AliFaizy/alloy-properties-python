# Alloy Properties: a Python package for materials design

Give the program a strength, stiffness or toughness, and it finds the composition of Zn(1-x)Mg(x)O that delivers it. It then predicts the full stress-strain curve of that alloy.

![Predicted stress-strain curve for a 12 GPa target](docs/example_12GPa.png)

## The problem

The database holds only nine simulated stress-strain curves, from pure ZnO (x = 0) to pure MgO (x = 1) in steps of 0.125. A designer usually needs an alloy between them. The program turns the nine curves into a continuous relationship and solves it for the target.

## How to run it

You need Python 3 with NumPy and Matplotlib.

```
pip install -r requirements.txt
python main.py
```

Run it from this folder, so it can find the `database` folder. The program asks for the property, the numerical methods and the target value, then prints the result and plots the curve. Close the plot window to finish.

## Example: an alloy with 12 GPa strength

Answers entered: `1` (strength), `2` (centered difference), `2` (Simpson 1/3), `3` (cubic interpolation), `1` (bisection), `12`.

| Result | Value |
|---|---|
| Composition | x = 0.451195 |
| Ultimate tensile strength | 11.9994 GPa |
| Young's modulus | 168.48 GPa |
| Toughness | 3.83 GJ/m³ |

Bisection takes 25 iterations. Newton-Raphson reaches the same x in 4.

## Numerical methods

| Step | Methods available |
|---|---|
| Young's modulus | Forward difference O(h) or centered difference O(h²) |
| Toughness | Trapezoidal rule or Simpson's 1/3 rule |
| Ultimate tensile strength | Largest stress on the curve |
| Property against composition | Newton interpolating polynomial, order 1, 2 or 3 |
| Solving for composition | Bisection or Newton-Raphson |

The numerical methods are written from scratch. NumPy is used to read the data and for absolute values, and Matplotlib draws the plot.

## Files

| File | What it does |
|---|---|
| `main.py` | Asks for the inputs and runs the program |
| `loaddatabase.py` | Imports the nine stress-strain curves |
| `curveproperties.py` | Works out stiffness, toughness and strength |
| `findcomposition.py` | Fits property against x and solves for the target |
| `interpcurve.py` | Builds the new alloy's full stress-strain curve |
| `plotcurve.py` | Draws it against the ZnO and MgO curves |
| `differentiation.py`, `trapezoidal.py`, `simpson.py`, `ultimatestrength.py` | Properties of one curve |
| `interpolation.py`, `newtonslope.py`, `selectpoints.py` | Newton interpolation, its slope, and choosing the nearest alloys |
| `propertyeqn.py`, `propertyslope.py`, `bisection.py`, `newtonraphson.py` | The equation to solve and the two solvers |
| `database/` | Nine data files: strain (%) and stress (GPa) for each composition |

## Limits

- The target must lie between the ZnO and MgO values. The program shows this range before asking for a target.
- The curves are simulated data, so the results are predictions and not measured properties.
