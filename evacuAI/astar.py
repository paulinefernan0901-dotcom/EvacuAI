import heapq

from simulation import COSTS, get_neighbors


def manhattan(cell, goal):
    return abs(cell[0] - goal[0]) + abs(cell[1] - goal[1])


def reconstruct_path(parents, cell):
    path = []
    while cell is not None:
        path.append(cell)
        cell = parents[cell]
    return path[::-1]


def route_cost(grid, path):
    """Total cost of entering every cell after the start."""
    return sum(COSTS[grid[r][c]] for r, c in path[1:])


def search(grid, start, centers, heuristic, visited=None):
    """Return (path or None, number of expanded nodes)."""
    goals = set(centers)
    h = heuristic(start, goals)
    open_set = [(h, h, start)]  # (f, h, cell): ties on f favor the lower h
    parents = {start: None}
    g_score = {start: 0}
    closed = set()

    while open_set:
        _, _, current = heapq.heappop(open_set)
        if current in closed:
            continue
        closed.add(current)
        if visited is not None:
            visited.append(current)

        if current in goals:
            return reconstruct_path(parents, current), len(closed)

        for neighbor in get_neighbors(grid, current):
            if neighbor in closed:
                continue
            row, col = neighbor
            cost = g_score[current] + COSTS[grid[row][col]]
            if cost < g_score.get(neighbor, float("inf")):
                parents[neighbor] = current
                g_score[neighbor] = cost
                h = heuristic(neighbor, goals)
                heapq.heappush(open_set, (cost + h, h, neighbor))

    return None, len(closed)


def astar(grid, start, centers, visited=None):
    """A* guided by the distance to the nearest evacuation center."""
    return search(grid, start, centers,
                  lambda cell, goals: min(manhattan(cell, g) for g in goals),
                  visited)


def dijkstra(grid, start, centers, visited=None):
    """Same search with no heuristic, used as the comparison."""
    return search(grid, start, centers, lambda cell, goals: 0, visited)