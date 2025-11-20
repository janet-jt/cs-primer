import os
import random
import time

OFFSETS = ((-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1))
WIDTH, HEIGHT, ITERATIONS, DELAY = 30, 10, 50, 0.01

random.seed(42)

def alive(grid, x, y):
    """
    Determine if cell is alive (True) or dead (False) at this location, in next generation
    """
    num_neighbors = sum(grid[(y + dy) % HEIGHT][(x + dx) % WIDTH] for dx, dy in OFFSETS)
    return 2 <= num_neighbors <= 3 if grid[y][x] else num_neighbors == 3


if __name__ == "__main__":
    cells = [[random.random() < 0.3 for _ in range(WIDTH)] for _ in range(HEIGHT)]
    
    for _ in range(ITERATIONS):
        os.system('clear')
        print('\n'.join(''.join('■' if x else '□' for x in row) for row in cells))
        print()
        cells = [[alive(cells, x, y) for x in range(WIDTH)] for y in range(HEIGHT)]
        time.sleep(DELAY)