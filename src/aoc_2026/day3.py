from pprint import pprint

from .treemaps import test1_1

TREE = "#"
GROUND = "."
grid = list(map(list, test1_1.splitlines()))
grid_height = len(grid)
grid_length = len(grid[0])
pprint(grid)
