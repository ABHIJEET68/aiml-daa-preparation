def tsp_simple(graph, current_pos, n, count, cost, path):
    global min_cost, optimal_path

    # Base Case: If all cities are visited and there is a link back to start
    if count == n and graph[current_pos][0] > 0:
        if cost + graph[current_pos][0] < min_cost:
            min_cost = cost + graph[current_pos][0]
            optimal_path = path + [0]
        return

    # Branching: Try every city as the next stop
    for i in range(n):
        # If city is not visited and there is a path
        if not visited[i] and graph[current_pos][i] > 0:
            
            # Bounding: Only explore if current cost is already better than min_cost
            if cost + graph[current_pos][i] < min_cost:
                visited[i] = True
                tsp_simple(graph, i, n, count + 1, cost + graph[current_pos][i], path + [i])
                
                # Backtracking
                visited[i] = False

# Example Data
# 0 represents no path (or self-loop)
dist_matrix = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

num_cities = len(dist_matrix)
visited = [False] * num_cities
visited[0] = True # Start at the first city

min_cost = float('inf')
optimal_path = []

# Start the solver
tsp_simple(dist_matrix, 0, num_cities, 1, 0, [0])

print(f"Minimum Cost: {min_cost}")
print(f"Optimal Path: {' -> '.join(map(str, optimal_path))}")