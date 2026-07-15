def print_maze(maze, path=None):

    display = []

    for row in maze:
        display.append(row[:])

    if path:
        for x, y in path:
            if display[x][y] == 0:
                display[x][y] = "*"

    for row in display:

        for cell in row:

            if cell == 1:
                print("█", end=" ")

            elif cell == "*":
                print("*", end=" ")

            else:
                print(".", end=" ")

        print()