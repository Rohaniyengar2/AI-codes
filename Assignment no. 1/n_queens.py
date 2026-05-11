"""
N-Queens Problem - Non-AI Implementation
Technique: Backtracking (Depth-First Search)
Constraint-satisfaction algorithm
"""

def is_safe(board, row, col, n):
    """
    Check if it's safe to place a queen at board[row][col].
    Checks:
    - Same column
    - Same diagonal (both directions)
    """
    # Check column (all rows above current row)
    for i in range(row):
        if board[i][col] == 1:
            return False
    
    # Check upper-left diagonal
    i, j = row - 1, col - 1
    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1
    
    # Check upper-right diagonal
    i, j = row - 1, col + 1
    while i >= 0 and j < n:
        if board[i][j] == 1:
            return False
        i -= 1
        j += 1
    
    return True

def solve_n_queens(board, row, n):
    """
    Solve N-Queens using backtracking.
    
    Algorithm:
    1. Place queen row by row
    2. For each column:
       - Check if safe
    3. If safe:
       - Place queen
       - Recurse to next row
    4. If no column works → backtrack
    """
    # Base case: All queens are placed
    if row >= n:
        return True
    
    # Try placing queen in each column of current row
    for col in range(n):
        # Check if safe to place queen
        if is_safe(board, row, col, n):
            # Place queen
            board[row][col] = 1
            
            # Recurse to next row
            if solve_n_queens(board, row + 1, n):
                return True
            
            # Backtrack: Remove queen if solution not found
            board[row][col] = 0
    
    # No column works → backtrack
    return False

def solve_n_queens_all(board, row, n, solutions):
    """
    Find all possible solutions for N-Queens problem.
    """
    # Base case: All queens are placed
    if row >= n:
        # Store a copy of the current solution
        solutions.append([row[:] for row in board])
        return
    
    # Try placing queen in each column of current row
    for col in range(n):
        # Check if safe to place queen
        if is_safe(board, row, col, n):
            # Place queen
            board[row][col] = 1
            
            # Recurse to next row
            solve_n_queens_all(board, row + 1, n, solutions)
            
            # Backtrack: Remove queen to find other solutions
            board[row][col] = 0

def display_board(board, n):
    """Display the board with queens."""
    print("\n" + "=" * (n * 4 + 1))
    for i in range(n):
        print("|", end="")
        for j in range(n):
            if board[i][j] == 1:
                print(" Q |", end="")
            else:
                print(" . |", end="")
        print()
        print("=" * (n * 4 + 1))
    print()

def display_solution_compact(board, n, solution_num=None):
    """Display solution in compact format."""
    if solution_num is not None:
        print(f"\nSolution {solution_num}:")
    for i in range(n):
        for j in range(n):
            if board[i][j] == 1:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()

def get_queen_positions(board, n):
    """Get positions of queens as (row, col) tuples."""
    positions = []
    for i in range(n):
        for j in range(n):
            if board[i][j] == 1:
                positions.append((i, j))
    return positions

def main():
    """Main function to solve N-Queens problem."""
    print("=== N-Queens Problem Solver ===")
    print("Using Backtracking (Depth-First Search)")
    print()
    
    while True:
        try:
            n = int(input("Enter the number of queens (N): "))
            if n <= 0:
                print("Please enter a positive number.")
                continue
            if n == 2 or n == 3:
                print(f"Note: No solution exists for N={n}")
            break
        except ValueError:
            print("Invalid input! Please enter a number.")
    
    # Initialize board
    board = [[0 for _ in range(n)] for _ in range(n)]
    
    # Ask user if they want one solution or all solutions
    print("\nOptions:")
    print("1. Find one solution")
    print("2. Find all solutions")
    
    choice = input("Enter choice (1 or 2): ").strip()
    
    if choice == "1":
        # Find one solution
        print(f"\nSolving {n}-Queens problem...")
        
        if solve_n_queens(board, 0, n):
            print(f"\nSolution found for {n}-Queens:")
            display_board(board, n)
            
            positions = get_queen_positions(board, n)
            print("Queen positions (row, col):")
            for idx, pos in enumerate(positions, 1):
                print(f"  Queen {idx}: {pos}")
        else:
            print(f"\nNo solution exists for {n}-Queens problem.")
    
    elif choice == "2":
        # Find all solutions
        solutions = []
        solve_n_queens_all(board, 0, n, solutions)
        
        if solutions:
            print(f"\nFound {len(solutions)} solution(s) for {n}-Queens:")
            
            if len(solutions) <= 10:
                # Display all if 10 or fewer
                for idx, solution in enumerate(solutions, 1):
                    display_solution_compact(solution, n, idx)
            else:
                # Display first few and give option to see more
                print(f"\nDisplaying first 5 solutions:")
                for idx in range(5):
                    display_solution_compact(solutions[idx], n, idx + 1)
                
                if input(f"\nShow all {len(solutions)} solutions? (y/n): ").lower() == 'y':
                    for idx in range(5, len(solutions)):
                        display_solution_compact(solutions[idx], n, idx + 1)
                
                print(f"\nTotal solutions: {len(solutions)}")
        else:
            print(f"\nNo solution exists for {n}-Queens problem.")
    
    else:
        print("Invalid choice!")

if __name__ == "__main__":
    main()
    
    # Option to solve again
    while input("\nSolve another N-Queens problem? (y/n): ").lower() == 'y':
        main()
    
    print("Thanks for using N-Queens solver!")
