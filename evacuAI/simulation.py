import random

DRY, SHALLOW, MODERATE, DEEP, OBSTRUCTED = 0, 1, 2, 3, 4
COSTS = {DRY: 1, SHALLOW: 3, MODERATE: 6}  # DEEP and OBSTRUCTED are impassable
DEPTH_WEIGHTS = [0.40, 0.35, 0.25]  # chance a flood patch is shallow, moderate, deep
MOVES = [(-1, 0), (1, 0), (0, -1), (0, 1)]
OBSTACLE_RATE = 0.05
FLOOD_RATES = {"none": 0.0, "partial": 0.20, "extensive": 0.35, "unreachable": 0.20}
NEW_PATCH_CHANCE = 0.05  # chance that the next flooded cell starts a new patch
CENTER_COUNT = 3


def get_neighbors(grid, cell):
    """Return the passable cells directly above, below, left, and right."""
    size = len(grid)
    row, col = cell
    for d_row, d_col in MOVES:
        r, c = row + d_row, col + d_col
        if 0 <= r < size and 0 <= c < size and grid[r][c] in COSTS:
            yield (r, c)


def add_clustered_flood(grid, rate, rng):
    """Flood about `rate` of the map in connected patches that grow outward."""
    size = len(grid)
    target = int(rate * size * size)
    flooded = []

    while len(flooded) < target:
        if not flooded or rng.random() < NEW_PATCH_CHANCE:
            row, col = rng.randrange(size), rng.randrange(size)
            depth = rng.choices([SHALLOW, MODERATE, DEEP], DEPTH_WEIGHTS)[0]
        else:
            row, col = rng.choice(flooded)
            depth = grid[row][col]  # a growing patch keeps its depth
            d_row, d_col = rng.choice(MOVES)
            row, col = row + d_row, col + d_col
        if 0 <= row < size and 0 <= col < size and grid[row][col] == DRY:
            grid[row][col] = depth
            flooded.append((row, col))


def create_map(size, scenario, seed):
    """Create a reproducible square map with a start and several centers."""
    rng = random.Random(seed)
    grid = [[DRY] * size for _ in range(size)]

    for row in range(size):
        for col in range(size):
            if rng.random() < OBSTACLE_RATE:
                grid[row][col] = OBSTRUCTED

    add_clustered_flood(grid, FLOOD_RATES[scenario], rng)

    cells = [(r, c) for r in range(size) for c in range(size)]
    start = rng.choice(cells)
    far = [cell for cell in cells
           if abs(start[0] - cell[0]) + abs(start[1] - cell[1]) >= size // 2]
    centers = rng.sample(far, CENTER_COUNT)

    for r, c in [start] + centers:
        grid[r][c] = DRY

    if scenario == "unreachable":
        for row, col in centers:
            for d_row, d_col in MOVES:
                r, c = row + d_row, col + d_col
                if 0 <= r < size and 0 <= c < size:
                    grid[r][c] = DEEP

    return grid, start, centers