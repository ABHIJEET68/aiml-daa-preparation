def solve_knapsack(weights, values, capacity, index, current_value):
    # BASE CASE:
    # If we have run out of items OR the bag is full, stop and return the value
    if index >= len(weights) or capacity <= 0:
        return current_value

    # OPTION 1: Include the current item
    # We only do this if the item actually fits in the remaining capacity
    res_with = 0
    if weights[index] <= capacity:
        res_with = solve_knapsack(
            weights, 
            values, 
            capacity - weights[index], # Subtract weight from capacity
            index + 1,                 # Move to the next item
            current_value + values[index] # Add item value to total
        )

    # OPTION 2: Exclude the current item
    # We just move to the next item without changing capacity or value
    res_without = solve_knapsack(
        weights, 
        values, 
        capacity, 
        index + 1, 
        current_value
    )

    # Return the maximum of the two choices
    return max(res_with, res_without)

# --- Execution ---
if __name__ == "__main__":
    # Input data
    item_weights = [10, 20, 30]
    item_values = [60, 100, 120]
    knapsack_capacity = 50

    # Start the recursion at index 0 with 0 value
    max_profit = solve_knapsack(item_weights, item_values, knapsack_capacity, 0, 0)

    print(f"Items available: Weights {item_weights}, Values {item_values}")
    print(f"Knapsack Capacity: {knapsack_capacity}")
    print("-" * 30)
    print(f"The maximum value you can carry is: {max_profit}")