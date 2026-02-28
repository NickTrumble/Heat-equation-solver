#data structure for the project

import numpy as np

def define_grid(grid_size):
    grid = np.zeros((grid_size, grid_size))#grid of zeros
    mid = grid_size // 2
    d = 10
    grid[mid - d: mid + d, mid - d: mid + d] = -100.0 #floating point hot spot
    grid[mid - d//2: mid + d//2, mid - d//2: mid + d//2] = 100.0 #floating point hot spot
    return grid