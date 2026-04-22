import heapq

class Node:
    def __init__(self, position, parent=None):
        self.position = position
        self.parent = parent
        self.g = 0  # Distance from start
        self.h = 0  # Heuristic distance to goal
        self.f = 0  # Total cost

    def __lt__(self, other):
        return self.f < other.f

def heuristic(current, goal):
    # Manhattan distance: simplest for grid-based games
    return abs(current[0] - goal[0]) + abs(current[1] - goal[1])

def astar(grid, start, end):
    start_node = Node(start)
    goal_node = Node(end)

    open_list = []  # Nodes to be evaluated (Priority Queue)
    closed_set = set() # Nodes already evaluated

    heapq.heappush(open_list, start_node)

    while open_list:
        # Get the node with the lowest f cost
        current_node = heapq.heappop(open_list)
        closed_set.add(current_node.position)

        # Check if we reached the goal
        if current_node.position == goal_node.position:
            path = []
            while current_node:
                path.append(current_node.position)
                current_node = current_node.parent
            return path[::-1] # Return reversed path

        # Generate neighbors (Up, Down, Left, Right)
        neighbors = [(0, -1), (0, 1), (-1, 0), (1, 0)]
        for new_position in neighbors:
            node_pos = (current_node.position[0] + new_position[0], 
                        current_node.position[1] + new_position[1])

            # Within boundaries?
            if (node_pos[0] < 0 or node_pos[0] >= len(grid) or 
                node_pos[1] < 0 or node_pos[1] >= len(grid[0])):
                continue

            # Is it a wall?
            if grid[node_pos[0]][node_pos[1]] != 0:
                continue

            if node_pos in closed_set:
                continue

            # Create neighbor node
            neighbor = Node(node_pos, current_node)
            neighbor.g = current_node.g + 1
            neighbor.h = heuristic(neighbor.position, goal_node.position)
            neighbor.f = neighbor.g + neighbor.h

            # Check if neighbor is already in open list with a lower cost
            if any(open_node for open_node in open_list if neighbor.position == open_node.position and neighbor.g > open_node.g):
                continue

            heapq.heappush(open_list, neighbor)

    return None # No path found

# --- Example Usage ---
# 0 = Path, 1 = Wall
game_map = [
    [0, 0, 0, 0, 1],
    [1, 1, 0, 1, 0],
    [0, 0, 0, 0, 0],
    [0, 1, 1, 1, 0],
    [0, 0, 0, 0, 0]
]

start = (0, 0)
goal = (4, 4)

path = astar(game_map, start, goal)
print(f"Path found: {path}")