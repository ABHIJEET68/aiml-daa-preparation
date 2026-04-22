def is_safe(graph, colors, vertex, color):
    """
    Checks if it's safe to assign `color` to `vertex`.
    It is safe if no adjacent vertex has the same color.
    """
    for i in range(len(graph)):
        # If there is an edge AND the adjacent node has the same color
        if graph[vertex][i] == 1 and colors[i] == color:
            return False
    return True

def graph_coloring_backtrack(graph, m, colors, vertex):
    # Base case: If all vertices are colored, we found a solution
    if vertex == len(graph):
        return True

    # Try assigning each color from 1 to m to the current vertex
    for c in range(1, m + 1):
        # Bound evaluation: Check if the constraint is satisfied
        if is_safe(graph, colors, vertex, c):
            colors[vertex] = c  # Branching: Assign the color

            # Recursively try to color the next vertex
            if graph_coloring_backtrack(graph, m, colors, vertex + 1):
                return True

            # Backtracking: Remove color if it doesn't lead to a solution
            colors[vertex] = 0

    # If no color works for this vertex, trigger backtracking
    return False

def solve_graph_coloring(graph, m):
    n = len(graph)
    # Initialize all vertices with color 0 (uncolored)
    colors = [0] * n

    # Start the backtracking process from vertex 0
    if not graph_coloring_backtrack(graph, m, colors, 0):
        print(f"No solution exists using {m} colors.")
        return False

    print(f"Solution found using {m} colors:")
    for vertex, color in enumerate(colors):
        print(f"Vertex {vertex} ---> Color {color}")
    return True

# Example Usage:
# Adjacency matrix for a simple 4-node graph (e.g., a square with a diagonal)
#    (0)---(1)
#     | \   |
#     |  \  |
#     |   \ |
#    (3)---(2)
graph_matrix = [
    [0, 1, 1, 1],
    [1, 0, 1, 0],
    [1, 1, 0, 1],
    [1, 0, 1, 0]
]

m_colors = 3
solve_graph_coloring(graph_matrix, m_colors)