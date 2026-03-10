This is a small terminal-based pathfinding tool for solving grid mazes with Dijkstra and A*.

The project reads a maze from a text file, finds a path from S to G, and prints the solved maze to stdout.


Maze format: 

- # = wall
- . = open cell
- S = start
- G = goal

Example:

##########
#S..#....#
#.#.#.##.#
#.#...#G.#
##########