import pytest

from src.grid import Grid


VALID_MAZE = """\
#####
#S..#
#.#G#
#####
"""

INVALID_MAZE_BAD_CHAR = """\
#####
#Sx.#
#.#G#
#####
"""

INVALID_MAZE_MISSING_GOAL = """\
#####
#S..#
#.#.#
#####
"""


def test_grid_parses_valid_maze() -> None:
    grid = Grid.from_text(VALID_MAZE)
    assert grid.start == (1, 1)
    assert grid.goal == (2, 3)
    assert grid.height == 4
    assert grid.width == 5


def test_grid_neighbors_skip_walls() -> None:
    grid = Grid.from_text(VALID_MAZE)
    assert sorted(grid.neighbors((1, 1))) == [(1, 2), (2, 1)]


def test_grid_rejects_invalid_character() -> None:
    with pytest.raises(ValueError):
        Grid.from_text(INVALID_MAZE_BAD_CHAR)


def test_grid_requires_goal() -> None:
    with pytest.raises(ValueError):
        Grid.from_text(INVALID_MAZE_MISSING_GOAL)