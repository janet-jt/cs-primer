import os
import random
import time

WIDTH, HEIGHT, ITERATIONS, DELAY  = 30, 10, 50, 0.01
OFFSETS = ((-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1))


def count_neighbors(grid, x, y):
    count = 0
    for dx, dy in OFFSETS:
            if grid[(y + dy) % HEIGHT][(x + dx) % WIDTH]:
                count += 1
    return count


def apply_rules(cell, neighbor_count):
    if cell:
        return 2 <= neighbor_count <= 3
    else:
        return neighbor_count == 3


def step(grid):
    new_grid = [[False for _ in range(WIDTH)] for _ in range(HEIGHT)]
    for y in range(HEIGHT):
        for x in range(WIDTH):
            cell = grid[y][x]
            neighbor_count = count_neighbors(grid, x, y)
            new_state = apply_rules(cell, neighbor_count)
            new_grid[y][x] = new_state
    return new_grid


def display(grid):
    for y in range(HEIGHT):
        for x in range(WIDTH):
            print('■' if grid[y][x] else '□', end='')
        print()
    print()


if __name__ == "__main__":
    grid = [[random.random() < 0.3 for _ in range(WIDTH)] for _ in range(HEIGHT)]

    for i in range(ITERATIONS):
        os.system('clear')
        display(grid)
        grid = step(grid)
        time.sleep(DELAY)
