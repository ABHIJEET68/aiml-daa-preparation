def solve_knapsack(values, weights, capacity):
    n = len(values)
    # Create a 2D DP table initialized with 0
    # Rows represent items, Columns represent weight capacity
    dp = [[0 for _ in range(capacity + 1)] for _ in range(n + 1)]

    # Build the table in a bottom-up manner
    for i in range(1, n + 1):
        for w in range(1, capacity + 1):
            if weights[i-1] <= w:
                # Max of (including current item, excluding current item)
                dp[i][w] = max(values[i-1] + dp[i-1][w - weights[i-1]], 
                               dp[i-1][w])
            else:
                # Cannot include current item
                dp[i][w] = dp[i-1][w]

    return dp[n][capacity]

# Example Usage
if __name__ == "__main__":
    values = [60, 100, 120]
    weights = [10, 20, 30]
    knapsack_capacity = 50

    result = solve_knapsack(values, weights, knapsack_capacity)
    print(f"Maximum value in 0-1 Knapsack = {result}")