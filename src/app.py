import argparse
from pathlib import Path

from src.grid import Grid
from src.solver import solve
from src.utils import render_solution


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Solve a maze with pathfinding.")
    parser.add_argument("--maze", required=True, help="Path to maze file")
    parser.add_argument(
        "--algorithm",
        choices=["astar", "dijkstra"],
        default="astar",
        help="Algorithm to use",
    )
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    maze_path = Path(args.maze)
    raw = maze_path.read_text(encoding="utf-8")

    grid = Grid.from_text(raw)
    path, visited_count = solve(grid, args.algorithm)

    print(f"algorithm={args.algorithm}")
    print(f"visited={visited_count}")

    if path:
        print(render_solution(grid, path))
    else:
        print("No path found")


if __name__ == "__main__":
    main()