"""

    Filename: brute_force.py
    Algorithm: Brute Force Algorithm 

    Purpose: This algorithm tries every combination of torch placements, and then returns
    the best solution.

    Author: Gillian

"""

# Imports
import sys
import time
from itertools import combinations
from torches import _light_area, place_torches, WALL 

# Read rows of 0 and x (empty and wall)
def load_grid(path):

    # Opens the file and returns the matrix 
    with open(path) as f:
        return [line.strip().replace(" ", "") for line in f if line.strip()]

# Brute force function
def brute_force(grid):

    # Number every cell that needs light 
    cells = [(r,c) for r, row in enumerate(grid)
             for c, ch in enumerate(row) if ch != WALL]
    
    # Nothing to light 
    if not cells:
        return [], 0
    
    # Dictionary 
    index = {cell: i for i, cell in enumerate(cells)}

    # Check what a torch on each cell would light 
    cover = []
    for cell in cells:
        mask = 0
        for pos in _light_area(grid, cell):
            mask |= 1 << index[pos]
        cover.append(mask)

    # Define every cell is lit 
    everything = (1 << len(cells)) - 1
    operations = 0

    # Try every combination-- the actual brute force 
    for k in range(1, len(cells) + 1):
        for combo in combinations(range(len(cells)), k):
            operations += 1
            lit = 0
            for i in combo:
                lit |= cover[i]
            if lit == everything:
                return [cells[i] for i in combo], operations 

    # Guard 
    return [], operations 

# Runs the program
if __name__ == "__main__":

    # Creates the grid 
    grid = load_grid(sys.argv[1])

    # Calls the brute force function 
    start = time.perf_counter()
    torches, operations = brute_force(grid)
    elapsed = time.perf_counter() - start

    # Displays the torch count, operations count, and the cave visual 
    print("\n")
    print("Torches:", len(torches))
    print("Operations:", operations)
    print("\n")
    for row in place_torches(grid, torches):
        print(*row)
    print("\n")