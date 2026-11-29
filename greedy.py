import torches
from torches import UNLIT, TORCH, LIT, WALL, place_torches, _light_area
import sys

# Read rows of 0 and x (empty and wall)
def load_grid(path):

    # Opens the file and returns the matrix 
    with open(path) as f:
        return [list(line.strip().replace(" ", "")) for line in f if line.strip()]

def torch_light_distance(A, B):
    return abs(A[0] - B[0]) + abs(A[1] - B[1])

def greedy(grid):

    #Counts how many rows and columns there are
    numRows, numCols = len(grid), len(grid[0])

    #Finds all the possible torch placements and how much area they light up
    possiblePlacement = {}
    for row in range(numRows):
        for col in range(numCols):
            if grid[row][col] == UNLIT:
                cell = (row, col)
                possiblePlacement[cell] = _light_area(grid, cell)

    numTorches = 0
    lastPlacement = None
    torchPlacement = []
    operations = 0

    #Select an optimal placement, places a torch and then finds the next most optimal placement
    while True:
        optimalPlacement = None
        optimalAreaLit = 0

        #Loops through possible torch placements finding the optimal placement and placing a torch in the grid
        for placement, area in possiblePlacement.items():
            operations += 1
            areaLit = 0

            #Counts how much area a torch placement would light
            for (row, col) in area:
                if grid[row][col] == UNLIT:
                    areaLit += 1

            #If the area lit by a torch is greater than the current optimal area lit then it replaces the area lit and placement to the new optimal torch
            if areaLit > optimalAreaLit:
                optimalAreaLit = areaLit
                optimalPlacement = placement

            #Second condition if the area and optimal area lit are equal, chooses the placement taht is closest to the last placed torch
            elif areaLit == optimalAreaLit and optimalPlacement is not None and lastPlacement is not None:

                if torch_light_distance(placement, lastPlacement) < torch_light_distance(optimalPlacement, lastPlacement):
                    optimalPlacement = placement

        #Breaks when there are no optimal placements left / the grid is fully lit
        if optimalPlacement is None:
            break

        #Stores the last placed torch location
        lastPlacement = optimalPlacement

        #Places a torch in the grid
        grid = place_torches(grid, [optimalPlacement])

        #Can use to view grid between torch placements
        # for row in grid:
        #     print(*row)

        #Stores the placed torch locations
        torchPlacement.append(optimalPlacement)

        #Removes the placed torch from possible placements
        del possiblePlacement[optimalPlacement]

    return torchPlacement, operations

if __name__ == "__main__":
    # Creates the grid 
    grid = load_grid(sys.argv[1])