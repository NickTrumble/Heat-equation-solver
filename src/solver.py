#updates things, e.g. u_new = u_old + r * laplace (inside brackets)
import numpy as np

def update_grid(grid, r):
    size = len(grid)
    new_grid = np.zeros((size, size))
    for x in range(0, size - 1):
        for y in range(0, size - 1):
            u11 = grid[x, y]
            u01 = grid[x-1, y]
            u10 = grid[x, y-1]
            u12 = grid[x+1, y]
            u21 = grid[x, y+1]

            un11 = u11 + r * (u01 + u10 + u12 + u21 - 4 * u11)
            new_grid[x, y] = un11

    return new_grid