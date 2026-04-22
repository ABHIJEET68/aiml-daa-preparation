class Item:
    def __init__(self, value, weight):
        self.value = value
        self.weight = weight
        self.ratio = value / weight

def fractional_knapsack(capacity, items):
    # Sort items by value/weight ratio in descending order
    items.sort(key=lambda x: x.ratio, reverse=True)

    total_value = 0.0
    for item in items:
        if capacity == 0:
            break
        
        if item.weight <= capacity:
            # Take the whole item
            capacity -= item.weight
            total_value += item.value
        else:
            # Take a fraction of the item
            fraction = capacity / item.weight
            total_value += item.value * fraction
            capacity = 0  # Knapsack is now full

    return total_value

# Example Usage
if __name__ == "__main__":
    # Items: (Value, Weight)
    item_list = [Item(60, 10), Item(100, 20), Item(120, 30)]
    knapsack_capacity = 50

    max_value = fractional_knapsack(knapsack_capacity, item_list)
    print(f"Maximum value in Knapsack = {max_value}")