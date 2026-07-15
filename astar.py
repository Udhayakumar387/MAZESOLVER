import heapq

def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def astar(maze, start, goal):

    rows = len(maze)
    cols = len(maze[0])

    directions = [
        (0,1),
        (1,0),
        (0,-1),
        (-1,0)
    ]

    open_list = []

    heapq.heappush(open_list, (0, start))

    came_from = {}

    g_score = {start:0}

    while open_list:

        current = heapq.heappop(open_list)[1]

        if current == goal:

            path = []

            while current in came_from:
                path.append(current)
                current = came_from[current]

            path.append(start)
            path.reverse()

            return path

        for dx, dy in directions:

            neighbor = (current[0]+dx, current[1]+dy)

            x, y = neighbor

            if x < 0 or x >= rows:
                continue

            if y < 0 or y >= cols:
                continue

            if maze[x][y] == 1:
                continue

            tentative_g = g_score[current] + 1

            if neighbor not in g_score or tentative_g < g_score[neighbor]:

                came_from[neighbor] = current

                g_score[neighbor] = tentative_g

                f = tentative_g + heuristic(neighbor, goal)

                heapq.heappush(open_list, (f, neighbor))

    return None