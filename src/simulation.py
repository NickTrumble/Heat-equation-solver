#runs the full loop and generate matplot lib animations
import matplotlib.pyplot as plt
import matplotlib.animation as animation

from .boundary_conditions import *
from .grid import define_grid
from .solver import update_grid

def start(grid_size, diffusivity, boundary_size):
    time = 0.0
    max_step = 0.0
    max_time = 10.0

    max_step = (boundary_size / grid_size)**2 / (diffusivity * 4.0)
    T = .99 * max_step
    r = diffusivity * T / (boundary_size / grid_size)**2

    grid = define_grid(grid_size)

    fig, ax = plt.subplots()
    im = ax.imshow(grid, cmap='hot', origin='lower')
    plt.colorbar(im, ax=ax)

    def update(frames):
        #loop
        nonlocal grid, time
        if time < max_time:
            time += T
            grid = update_grid(grid, r)
            grid = dirichlet(grid)
            im.set_data(grid)
            ax.set_title(f'Time: {time:.4f} s')
            return [im]

    ani = animation.FuncAnimation(fig=fig, func=update, frames=40, interval=10)
    plt.show()