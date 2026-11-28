"""

    Filename: torches.py

    Purpose: This file contains the rules for torches and how they work. This allows us to pull
    functions to use on our algorithms, without having to worry about the torch mechanics.
    This was written using Claude.AI, since it does not involve our actual algorithms and
    we needed functioning torches for our proposed problem.

    Authors: Claude.AI

"""

UNLIT, TORCH, LIT, WALL = '0', 'T', '1', 'x'

TORCH_LEVEL = 7
TORCH_REACH = TORCH_LEVEL - 1

def place_torches(matrix, torches):
    """
    matrix:  2D list, 0 = empty
    torches: list of (row, col) positions
    radius:  how far the light reaches (a torch gives light 14, so 13 cells)
    Returns a new matrix with torches = 1 and lit cells = 2.
    """
    m = [list(row) for row in matrix]
    h, w = len(m), len(m[0])

    torches = [(r, c) for r, c in torches if 0 <= r < h and 0 <= c < w and m[r][c] != WALL]

    for torch in torches:
        for r, c in _light_area(m, torch):
            if m[r][c] == UNLIT:      
                m[r][c] = LIT

    for r, c in torches:
        m[r][c] = TORCH

    return m

def _has_line_of_sight(grid, a, b):
    """True if no wall sits on the straight line between the centres of a and b."""
    (r1, c1), (r2, c2) = a, b
    nr, nc = abs(r2 - r1), abs(c2 - c1)
    sr = 1 if r2 > r1 else -1
    sc = 1 if c2 > c1 else -1

    r, c = r1, c1
    ir = ic = 0
    while ir < nr or ic < nc:
        # compare how far along the line the next row/column crossing is
        decision = (1 + 2 * ic) * nr - (1 + 2 * ir) * nc
        if decision == 0:                       # line passes exactly through a corner
            if grid[r + sr][c] == WALL and grid[r][c + sc] == WALL:
                return False                    # squeezing between two walls
            r += sr; c += sc
            ir += 1; ic += 1
        elif decision < 0:
            c += sc; ic += 1
        else:
            r += sr; ir += 1
        if (r, c) != b and grid[r][c] == WALL:
            return False
    return True

def _light_area(grid, torch):
    reach = TORCH_REACH
    """
    Cells lit by a torch at `torch`: Minecraft's diamond shape
    (Manhattan distance <= reach), minus anything a wall blocks.
    Walls themselves are never lit.
    """
    rows, cols = len(grid), len(grid[0])
    tr, tc = torch
    area = set()
    for r in range(max(0, tr - reach), min(rows, tr + reach + 1)):
        for c in range(max(0, tc - reach), min(cols, tc + reach + 1)):
            if abs(r - tr) + abs(c - tc) > reach:      # outside the diamond
                continue
            if grid[r][c] == WALL:
                continue
            if _has_line_of_sight(grid, torch, (r, c)):
                area.add((r, c))
    return area

def remove_torch(grid, pos):
    reach=TORCH_REACH
    """
    Remove the torch at `pos` and unlight only the cells that no other torch
    still lights. Cells shared with other torches stay '1'.

    grid  : list of lists (or list of strings)
    pos   : (row, col) of the torch to remove
    reach : torch light distance in blocks (default 13)

    Returns a new grid. Raises ValueError if there is no torch at `pos`.
    Note: the grid can't tell torch light from other light sources, so any
    '1' cell inside the removed torch's area that no remaining torch covers
    is set to '0'.
    """
    g = [list(row) for row in grid]
    r0, c0 = pos
    if g[r0][c0] != TORCH:
        raise ValueError(f"No torch at {pos}")

    # What the removed torch was lighting (computed with it still in place)
    removed_area = _light_area(g, pos, reach)

    # Take the torch out; its own cell becomes a normal open cell
    g[r0][c0] = LIT

    # Everything the remaining torches still light
    still_lit = set()
    for r in range(len(g)):
        for c in range(len(g[0])):
            if g[r][c] == TORCH:
                still_lit |= _light_area(g, (r, c), reach)

    # Unlight only cells that were lit by the removed torch and nothing else
    for r, c in removed_area:
        if g[r][c] == LIT and (r, c) not in still_lit:
            g[r][c] = UNLIT
    return g

if __name__ == "__main__":
    grid = [
        "0000000000000000000000000000",
        "0000000000000000000000000000",
        "00000000xxxxxxxx000000000000",
        "00000000x000000x000000000000",
        "00000000x000000x000000000000",
        "000000000000000x000000000000",
        "0000000000000000000000000000",
        "0000000000000000000000000000"
    ]
    choice1 = input("First")
    choice2 = input("Second")
    choice = [(int(choice1), int(choice2))]
    result = place_torches(grid, choice)
    for row in result:
        print(*row)