def is_safe(v, graph, color, c):
    """
    Check if it is safe to assign color 'c' to vertex 'v'.
    We check if any adjacent vertex already has the same color.
    """
    for i in range(len(graph)):
        if graph[v][i] == 1 and color[i] == c:
            return False
    return True

def graph_coloring_util(graph, m, color, v):
    """
    A recursive utility function to solve the m-coloring problem.
    """
    # Base Case: If all vertices are assigned a color, return True
    if v == len(graph):
        return True

    # Try different colors (from 1 to m) for vertex v
    for c in range(1, m + 1):
        if is_safe(v, graph, color, c):
            color[v] = c

            # Recursively assign colors to the rest of the vertices
            if graph_coloring_util(graph, m, color, v + 1):
                return True

            # If assigning color 'c' doesn't lead to a solution, backtrack
            color[v] = 0

    return False

def solve_graph_coloring(graph, m):
    n = len(graph)
    color = [0] * n  # Initialize all colors as 0 (uncolored)

    if not graph_coloring_util(graph, m, color, 0):
        print("Solution does not exist with the given number of colors.")
        return False

    print(f"Solution exists. The assigned colors are: {color}")
    return True

# --- Example Usage ---
# Adjacency matrix representing the graph
# 1 indicates an edge between vertices, 0 indicates no edge
graph_matrix = [
    [0, 1, 1, 1],
    [1, 0, 1, 0],
    [1, 1, 0, 1],
    [1, 0, 1, 0]
]

num_colors = 3  # m

solve_graph_coloring(graph_matrix, num_colors)