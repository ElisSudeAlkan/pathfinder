from dataclasses import dataclass


@dataclass
class Grid:
    rows: list[list[str]]
    start: tuple[int, int]
    goal: tuple[int, int]

    @classmethod
    def from_text(cls, text: str) -> "Grid":
        lines = [list(line.rstrip("\n")) for line in text.splitlines() if line.strip()]
        if not lines:
            raise ValueError("maze is empty")

        width = len(lines[0])
        for line in lines:
            if len(line) != width:
                raise ValueError("maze rows must all have same width")

        start = None
        goal = None

        for r, row in enumerate(lines):
            for c, value in enumerate(row):
                if value == "S":
                    start = (r, c)
                elif value == "G":
                    goal = (r, c)
                elif value not in {"#", ".", "S", "G"}:
                    raise ValueError(f"invalid maze character: {value}")

        if start is None:
            raise ValueError("maze missing start")
        if goal is None:
            raise ValueError("maze missing goal")

        return cls(lines, start, goal)

    @property
    def height(self) -> int:
        return len(self.rows)

    @property
    def width(self) -> int:
        return len(self.rows[0])

    def in_bounds(self, pos: tuple[int, int]) -> bool:
        r, c = pos
        return 0 <= r < self.height and 0 <= c < self.width

    def is_wall(self, pos: tuple[int, int]) -> bool:
        r, c = pos
        return self.rows[r][c] == "#"

    def neighbors(self, pos: tuple[int, int]) -> list[tuple[int, int]]:
        r, c = pos
        candidates = [
            (r - 1, c),
            (r + 1, c),
            (r, c - 1),
            (r, c + 1),
        ]

        result = []
        for candidate in candidates:
            if self.in_bounds(candidate) and not self.is_wall(candidate):
                result.append(candidate)

        return result