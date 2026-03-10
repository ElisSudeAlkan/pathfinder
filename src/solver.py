import heapq

from src.grid import Grid


def heuristic(a: tuple[int, int], b: tuple[int, int]) -> int:
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def reconstruct_path(
    came_from: dict[tuple[int, int], tuple[int, int] | None],
    end: tuple[int, int],
) -> list[tuple[int, int]]:
    current = end
    path = []

    while current is not None:
        path.append(current)
        current = came_from.get(current)

    path.reverse()
    return path


def solve_dijkstra(grid: Grid) -> tuple[list[tuple[int, int]], int]:
    start = grid.start
    goal = grid.goal

    frontier: list[tuple[int, tuple[int, int]]] = []
    heapq.heappush(frontier, (0, start))

    came_from: dict[tuple[int, int], tuple[int, int] | None] = {start: None}
    cost_so_far: dict[tuple[int, int], int] = {start: 0}
    visited_count = 0

    while frontier:
        current_cost, current = heapq.heappop(frontier)
        visited_count += 1

        if current == goal:
            return reconstruct_path(came_from, goal), visited_count

        for neighbor in grid.neighbors(current):
            new_cost = current_cost + 1
            if neighbor not in cost_so_far or new_cost < cost_so_far[neighbor]:
                cost_so_far[neighbor] = new_cost
                came_from[neighbor] = current
                heapq.heappush(frontier, (new_cost, neighbor))

    return [], visited_count


def solve_astar(grid: Grid) -> tuple[list[tuple[int, int]], int]:
    start = grid.start
    goal = grid.goal

    frontier: list[tuple[int, tuple[int, int]]] = []
    heapq.heappush(frontier, (0, start))

    came_from: dict[tuple[int, int], tuple[int, int] | None] = {start: None}
    cost_so_far: dict[tuple[int, int], int] = {start: 0}
    visited_count = 0

    while frontier:
        _, current = heapq.heappop(frontier)
        visited_count += 1

        if current == goal:
            return reconstruct_path(came_from, goal), visited_count

        for neighbor in grid.neighbors(current):
            new_cost = cost_so_far[current] + 1
            if neighbor not in cost_so_far or new_cost < cost_so_far[neighbor]:
                cost_so_far[neighbor] = new_cost
                priority = new_cost + heuristic(neighbor, goal)
                came_from[neighbor] = current
                heapq.heappush(frontier, (priority, neighbor))

    return [], visited_count


def solve(grid: Grid, algorithm: str) -> tuple[list[tuple[int, int]], int]:
    if algorithm == "astar":
        return solve_astar(grid)
    if algorithm == "dijkstra":
        return solve_dijkstra(grid)
    raise ValueError(f"unsupported algorithm: {algorithm}")