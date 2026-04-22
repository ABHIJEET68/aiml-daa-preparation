def calculate_linear_regression(x, y):
    n = len(x)
    
    # Calculate the necessary sums
    sum_x = sum(x)
    sum_y = sum(y)
    sum_x_sq = sum(val**2 for val in x)
    sum_xy = sum(x[i] * y[i] for i in range(n))
    
    # Calculate slope (m)
    # Formula: (n*sum_xy - sum_x*sum_y) / (n*sum_x_sq - sum_x**2)
    numerator_m = (n * sum_xy) - (sum_x * sum_y)
    denominator_m = (n * sum_x_sq) - (sum_x**2)
    m = numerator_m / denominator_m
    
    # Calculate intercept (c)
    # Formula: (sum_y - m*sum_x) / n
    c = (sum_y - (m * sum_x)) / n
    
    return m, c

# Data from the table
hours_spent_x = [10, 9, 2, 15, 10, 16, 11, 16]
risk_score_y = [15, 80, 10, 50, 45, 98, 38, 93]

slope, intercept = calculate_linear_regression(hours_spent_x, risk_score_y)

print("--- Linear Regression Results ---")
print(f"Slope (m): {slope:.4f}")
print(f"Intercept (c): {intercept:.4f}")
print(f"Equation: y = {slope:.2f}x + ({intercept:.2f})")