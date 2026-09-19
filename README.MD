# Heat Equation Solver

A small Python solver for experimenting with heat diffusion on a 2D grid. Boundary conditions, the grid representation, numerical update, and display logic are kept in separate modules under `src`.

## Running

```text
pip install numpy matplotlib
python main.py
```

`main.py` currently starts a 50 by 50 simulation with diffusivity 10 and a one-cell boundary.

## Tests

The repository includes solver tests in `tests/test_solver.py`.

This project is an educational numerical experiment, not a validated engineering heat-transfer tool.
