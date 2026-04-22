def fibonacci_iterative(n):
    step_count = 0
    
    # Base cases for 0 and 1
    if n <= 0:
        step_count += 1
        return 0, step_count
    elif n == 1:
        step_count += 2
        return 1, step_count
    
    # Starting values: F(0) and F(1)
    a, b = 0, 1
    step_count += 2 # Two initial assignments
    
    # Loop from the 2nd number up to n
    for i in range(2, n + 1):
        step_count += 1 # Overhead for the loop (incrementing i)
        
        # Using your simple method:
        t = a           # 1 step: backup 'a' into 't'
        a = b           # 1 step: move 'b' into 'a'
        b = t + b       # 2 steps: one for addition, one for saving to 'b'
        
        step_count += 4 # Adding the 4 actions above to the total
        
    return b, step_count

# Example Usage
n_val = 10
result, total_steps = fibonacci_iterative(n_val)

print(f"Fibonacci({n_val}) = {result}")
print(f"Total steps taken: {total_steps}")