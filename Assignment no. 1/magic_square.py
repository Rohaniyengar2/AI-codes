"""
Magic Square - Non-AI Implementation
Technique: Mathematical Construction (Siamese Method)
Works only for odd-order magic squares (3×3, 5×5, 7×7, etc.)

Magic Constant: M = n(n² + 1) / 2
"""

def calculate_magic_constant(n):
    """
    Calculate the magic constant for an n×n magic square.
    Formula: M = n(n² + 1) / 2
    """
    return n * (n * n + 1) // 2

def create_magic_square(n):
    """
    Create an odd-order magic square using the Siamese Method.
    
    Algorithm:
    1. Start with 1 in the middle of the top row (row=0, col=n//2)
    2. For each next number:
       - Move up one row
       - Move right one column
       - If out of bounds → wrap around
       - If cell is occupied → move down one row instead
    3. Continue until n²
    """
    # Initialize n×n matrix with zeros
    magic_square = [[0 for _ in range(n)] for _ in range(n)]
    
    # Step 1: Place 1 in the middle of the top row
    row = 0
    col = n // 2
    magic_square[row][col] = 1
    
    # Step 2: Place numbers 2 to n²
    for num in range(2, n * n + 1):
        # Calculate next position: up one row, right one column
        new_row = (row - 1) % n  # Wrap around if row becomes -1
        new_col = (col + 1) % n  # Wrap around if col becomes n
        
        # Step 3: Check if cell is occupied
        if magic_square[new_row][new_col] != 0:
            # Collision: move down one row from current position
            new_row = (row + 1) % n
            new_col = col
        
        # Place the number
        magic_square[new_row][new_col] = num
        
        # Update current position
        row = new_row
        col = new_col
    
    return magic_square

def display_magic_square(magic_square, n, title="Magic Square"):
    """Display the magic square in a formatted grid."""
    # Calculate the maximum width needed for numbers
    max_num = n * n
    width = len(str(max_num)) + 1
    
    print(f"\n{title}:")
    print("=" * (n * (width + 2) + 1))
    
    for i in range(n):
        print("|", end="")
        for j in range(n):
            print(f" {magic_square[i][j]:>{width}}", end=" |")
        print()
        print("=" * (n * (width + 2) + 1))
    print()

def verify_magic_square(magic_square, n, magic_constant):
    """
    Verify that the magic square is valid.
    Check all rows, columns, and diagonals.
    """
    print(f"Magic Constant (M) = {magic_constant}")
    print("\nVerification:")
    
    all_valid = True
    
    # Check rows
    print("\nRows:")
    for i in range(n):
        row_sum = sum(magic_square[i])
        status = "✓" if row_sum == magic_constant else "✗"
        print(f"  Row {i}: {row_sum} {status}")
        if row_sum != magic_constant:
            all_valid = False
    
    # Check columns
    print("\nColumns:")
    for j in range(n):
        col_sum = sum(magic_square[i][j] for i in range(n))
        status = "✓" if col_sum == magic_constant else "✗"
        print(f"  Column {j}: {col_sum} {status}")
        if col_sum != magic_constant:
            all_valid = False
    
    # Check main diagonal (top-left to bottom-right)
    print("\nDiagonals:")
    main_diag_sum = sum(magic_square[i][i] for i in range(n))
    status = "✓" if main_diag_sum == magic_constant else "✗"
    print(f"  Main diagonal: {main_diag_sum} {status}")
    if main_diag_sum != magic_constant:
        all_valid = False
    
    # Check anti-diagonal (top-right to bottom-left)
    anti_diag_sum = sum(magic_square[i][n-1-i] for i in range(n))
    status = "✓" if anti_diag_sum == magic_constant else "✗"
    print(f"  Anti-diagonal: {anti_diag_sum} {status}")
    if anti_diag_sum != magic_constant:
        all_valid = False
    
    print()
    if all_valid:
        print("✅ Magic Square is VALID! All sums equal the magic constant.")
    else:
        print("❌ Magic Square is INVALID! Some sums do not match.")
    
    return all_valid

def rotate_90(matrix, n):
    """Rotate matrix 90 degrees clockwise."""
    return [[matrix[n-1-j][i] for j in range(n)] for i in range(n)]

def rotate_180(matrix, n):
    """Rotate matrix 180 degrees."""
    return [[matrix[n-1-i][n-1-j] for j in range(n)] for i in range(n)]

def rotate_270(matrix, n):
    """Rotate matrix 270 degrees clockwise (90 counter-clockwise)."""
    return [[matrix[j][n-1-i] for j in range(n)] for i in range(n)]

def flip_horizontal(matrix, n):
    """Flip matrix horizontally (mirror across vertical axis)."""
    return [[matrix[i][n-1-j] for j in range(n)] for i in range(n)]

def flip_vertical(matrix, n):
    """Flip matrix vertically (mirror across horizontal axis)."""
    return [[matrix[n-1-i][j] for j in range(n)] for i in range(n)]

def flip_main_diagonal(matrix, n):
    """Flip matrix across main diagonal (transpose)."""
    return [[matrix[j][i] for j in range(n)] for i in range(n)]

def flip_anti_diagonal(matrix, n):
    """Flip matrix across anti-diagonal."""
    return [[matrix[n-1-j][n-1-i] for j in range(n)] for i in range(n)]

def generate_all_variations(magic_square, n):
    """
    Generate all 8 possible variations of the magic square:
    - Original
    - 90° rotation
    - 180° rotation
    - 270° rotation
    - Horizontal flip
    - Vertical flip
    - Main diagonal flip (transpose)
    - Anti-diagonal flip
    """
    variations = []
    
    variations.append(("Original", magic_square))
    variations.append(("90° Clockwise Rotation", rotate_90(magic_square, n)))
    variations.append(("180° Rotation", rotate_180(magic_square, n)))
    variations.append(("270° Clockwise Rotation", rotate_270(magic_square, n)))
    variations.append(("Horizontal Flip (Left-Right Mirror)", flip_horizontal(magic_square, n)))
    variations.append(("Vertical Flip (Top-Bottom Mirror)", flip_vertical(magic_square, n)))
    variations.append(("Main Diagonal Flip (Transpose)", flip_main_diagonal(magic_square, n)))
    variations.append(("Anti-Diagonal Flip", flip_anti_diagonal(magic_square, n)))
    
    return variations

def show_example():
    """Show a worked example for 3×3 magic square."""
    print("\n" + "="*50)
    print("Example: 3×3 Magic Square Construction")
    print("="*50)
    
    n = 3
    magic_constant = calculate_magic_constant(n)
    
    print(f"\nMagic Constant: M = {n}({n}² + 1) / 2 = {n}({n*n} + 1) / 2 = {magic_constant}")
    
    print("\nConstruction Steps:")
    print("Number | Action")
    print("-------|" + "-"*40)
    print("   1   | Start at top-middle (row=0, col=1)")
    print("   2   | Up-right → wrap row (row=2, col=2)")
    print("   3   | Up-right (row=1, col=0)")
    print("   4   | Cell occupied → move DOWN (row=2, col=0)")
    print("   5   | Up-right (row=1, col=1)")
    print("   6   | Up-right (row=0, col=2)")
    print("   7   | Cell occupied → move DOWN (row=1, col=2)")
    print("   8   | Up-right → wrap both (row=0, col=0)")
    print("   9   | Up-right (row=2, col=1)")
    
    magic_square = create_magic_square(n)
    display_magic_square(magic_square, n)
    verify_magic_square(magic_square, n, magic_constant)

def main():
    """Main function to create and verify magic squares."""
    print("="*50)
    print("Magic Square Generator (Siamese Method)")
    print("="*50)
    print("Works only for ODD-order magic squares (3, 5, 7, ...)")
    print()
    
    while True:
        try:
            n = int(input("Enter the size of magic square (odd number ≥ 3): "))
            
            if n < 3:
                print("Size must be at least 3. Please try again.")
                continue
            
            if n % 2 == 0:
                print("Size must be ODD (3, 5, 7, ...). Please try again.")
                continue
            
            break
        except ValueError:
            print("Invalid input! Please enter a number.")
    
    # Calculate magic constant
    magic_constant = calculate_magic_constant(n)
    
    # Create magic square
    print(f"\nGenerating {n}×{n} magic square using Siamese Method...")
    magic_square = create_magic_square(n)
    
    # Generate all 8 variations
    print("\n" + "="*70)
    print("ALL POSSIBLE OUTCOMES (8 Symmetrical Variations)")
    print("="*70)
    print("Note: All variations are valid magic squares with the same magic constant!")
    
    variations = generate_all_variations(magic_square, n)
    
    # Display all variations
    for i, (name, variant) in enumerate(variations, 1):
        print(f"\n{i}. {name}")
        display_magic_square(variant, n, name)
    
    # Verify one of them (all are valid)
    print("\n" + "="*70)
    print("VERIFICATION (Original Magic Square)")
    print("="*70)
    verify_magic_square(magic_square, n, magic_constant)
    
    # Show summary
    print(f"\n✨ Total variations shown: 8")
    print(f"   All have Magic Constant M = {magic_constant}")

if __name__ == "__main__":
    # Ask if user wants to see example first
    choice = input("Do you want to see a 3×3 example first? (y/n): ").lower()
    
    if choice == 'y':
        show_example()
        print("\n" + "="*50)
        if input("\nCreate your own magic square? (y/n): ").lower() != 'y':
            print("Thanks for using Magic Square Generator!")
            exit()
    
    main()
    
    # Option to create another
    while input("\nCreate another magic square? (y/n): ").lower() == 'y':
        main()
    
    print("Thanks for using Magic Square Generator!")
