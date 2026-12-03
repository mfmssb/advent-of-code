# %%
import sys
import numpy as np

root_path = "/home/onyxia/work/advent-of-code/aoc_2026"
sys.path.insert(0, root_path)

from aoc_local_tools import parse_data
# %%
data = parse_data(f"{root_path}/03/data/data1.txt")
grid = data
# %%
# grid = data[-5:]

HEIGHT = len(grid)
WIDTH = len(grid[0])

def point_is_within_bounds(xy: tuple[int, int]) -> bool:
    """ Check if a single point (x, y) is within grid bounds. Remember notation grid[y][x] """
    x, y = xy

    width_check = 0 <= x < WIDTH
    height_check = 0 <= y < HEIGHT

    return width_check and height_check


def points_are_within_bounds(points: list[tuple[int, int]]) -> bool:
    """ Check if all points (x, y) in a list is within bounds """
    for p in points:
        if not point_is_within_bounds(p):
            return False
    return True


def get_all_square_corners(x, y, dx, dy) -> list[tuple[int, int]]:
    """ Points in clockwise order starting top left """
    OP = np.array([x, y])
    u = np.array([dx, dy])
    v = np.array([-dy, dx])

    corners = [OP, OP + u, OP + u + v, OP + v]

    return [tuple(c.tolist()) for c in corners]


def all_corners_are_trees(points: list[tuple[int, int]], grid: list[str], tree_symbol="#") -> bool:
    for p in points:
        x, y = p
        if grid[y][x] != tree_symbol:
            return False
    return True


def find_num_squares(grid: list[str], only_horizontal: bool) -> int:
    squares = set()
    # iterate top left corner (x, y)
    for x in range(WIDTH-1):
        for y in range(HEIGHT-1):
            if grid[y][x] == "#":
                # iterate all vectors defining a square
                for dx in range(1, WIDTH-x):
                    dy_range = 1 if only_horizontal else HEIGHT-y
                    for dy in range(0, dy_range):
                        corners = get_all_square_corners(x, y, dx, dy)
                        if not points_are_within_bounds(corners):
                            continue
                        if not all_corners_are_trees(corners, grid):
                            continue
                        squares.add(tuple(corners))
    return len(squares)    


# %%
print("Part1:", find_num_squares(grid, only_horizontal=True))

# %%
print("Part2:", find_num_squares(grid, only_horizontal=False))

