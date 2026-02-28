#sets pararmeters, and starts the sim with calling simulation.py
from src.simulation import start

grid_size = 50 #50x50 tiles
diffusivity = 10
boundary_size = 1

start(grid_size, diffusivity, boundary_size)