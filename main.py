from maze import maze, start, goal
from astar import astar
from utils import print_maze

print("Original Maze\n")

print_maze(maze)

path = astar(maze, start, goal)

print()

if path:

    print("Shortest Path")

    print(path)

    print("\nSolved Maze\n")

    print_maze(maze, path)

else:

    print("No Path Found")