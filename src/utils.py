from src.grid import Grid


def render_solution(grid: Grid, path: list[tuple[int, int]]) -> str:
    copied = [row[:] for row in grid.rows]

    for r, c in path:
        if copied[r][c] not in {"S", "G"}:
            copied[r][c] = "*"

    return "\n".join("".join(row) for row in copied)