from src.grid import Grid
from src.solver import solve
from src.utils import render_solution


SIMPLE_MAZE = """\
#######
#S...G#
#######
"""

BRANCHED_MAZE = """\
#########
#S#.....#
#.#.###.#
#...#...#
###.#G###
#.......#
#########
"""

NO_PATH_MAZE = """\
#######
#S#.#G#
#######
"""


def test_astar_finds_path() -> None:
    grid = Grid.from_text(SIMPLE_MAZE)
    path, visited = solve(grid, "astar")
    assert path[0] == grid.start
    assert path[-1] == grid.goal
    assert visited > 0


def test_dijkstra_finds_path() -> None:
    grid = Grid.from_text(SIMPLE_MAZE)
    path, visited = solve(grid, "dijkstra")
    assert path[0] == grid.start
    assert path[-1] == grid.goal
    assert visited > 0


def test_no_path_returns_empty_path() -> None:
    grid = Grid.from_text(NO_PATH_MAZE)
    path, visited = solve(grid, "astar")
    assert path == []
    assert visited > 0


def test_render_solution_marks_path_cells() -> None:
    grid = Grid.from_text(SIMPLE_MAZE)
    path, _ = solve(grid, "astar")
    rendered = render_solution(grid, path)
    assert "*" in rendered
    assert "S" in rendered
    assert "G" in rendered


def test_branched_maze_is_solved() -> None:
    grid = Grid.from_text(BRANCHED_MAZE)
    path, _ = solve(grid, "dijkstra")
    assert path
    assert path[0] == grid.start
    assert path[-1] == grid.goal