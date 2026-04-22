def solve_n_queens(n):
    solutions = []
    # Initialize an empty board
    board = [['.' for _ in range(n)] for _ in range(n)]

    # Branch & Bound state tracking
    # These arrays tell us in O(1) time if a line of attack is already occupied
    cols = [False] * n
    pos_diag = [False] * (2 * n - 1) # Tracks rows + cols
    neg_diag = [False] * (2 * n - 1) # Tracks rows - cols + (n - 1)

    def backtrack(row):
        # Base case: If we successfully placed a queen in every row, we found a solution
        if row == n:
            solutions.append(["".join(r) for r in board])
            return

        for col in range(n):
            pd = row + col
            nd = row - col + (n - 1)

            # Bound evaluation: If the position is under attack, prune this branch
            if cols[col] or pos_diag[pd] or neg_diag[nd]:
                continue

            # Branching: Place the queen and update our bounds
            board[row][col] = 'Q'
            cols[col] = True
            pos_diag[pd] = True
            neg_diag[nd] = True

            # Recursively try to place a queen in the next row
            backtrack(row + 1)

            # Backtracking: Remove the queen and remove the bounds to explore other paths
            board[row][col] = '.'
            cols[col] = False
            pos_diag[pd] = False
            neg_diag[nd] = False

    # Start the algorithm at row 0
    backtrack(0)
    
    return solutions

# Example usage:
n = 4
results = solve_n_queens(n)
print(f"Found {len(results)} solutions for {n}-Queens.")
for idx, res in enumerate(results):
    print(f"\nSolution {idx + 1}:")
    for r in res:
        print(r)