

def initialize_board():
    """Initialize a 3x3 board with empty cells."""
    return [[' ' for _ in range(3)] for _ in range(3)]

def display_board(board):
    """Display the current state of the board."""
    print("\n")
    for i in range(3):
        print(f" {board[i][0]} | {board[i][1]} | {board[i][2]} ")
        if i < 2:
            print("-----------")
    print("\n")

def is_valid_move(board, row, col):
    """Validate if the move is within bounds and cell is empty."""
    if row < 0 or row > 2 or col < 0 or col > 2:
        return False
    return board[row][col] == ' '

def make_move(board, row, col, player):
    """Update the board with the player's move."""
    board[row][col] = player

def check_rows(board, player):
    """Check if player has won in any row."""
    for row in board:
        if all(cell == player for cell in row):
            return True
    return False

def check_columns(board, player):
    """Check if player has won in any column."""
    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True
    return False

def check_diagonals(board, player):
    """Check if player has won in any diagonal."""
    # Main diagonal (top-left to bottom-right)
    if all(board[i][i] == player for i in range(3)):
        return True
    # Anti-diagonal (top-right to bottom-left)
    if all(board[i][2-i] == player for i in range(3)):
        return True
    return False

def check_winner(board, player):
    """Check if the current player has won."""
    return (check_rows(board, player) or 
            check_columns(board, player) or 
            check_diagonals(board, player))

def is_board_full(board):
    """Check if the board is full (draw condition)."""
    return all(board[row][col] != ' ' for row in range(3) for col in range(3))

def get_player_input(player):
    """Get valid row and column input from player."""
    while True:
        try:
            print(f"Player {player}'s turn")
            row = int(input("Enter row (0-2): "))
            col = int(input("Enter column (0-2): "))
            return row, col
        except ValueError:
            print("Invalid input! Please enter numbers between 0 and 2.")

def play_game():
    """Main game loop."""
    board = initialize_board()
    current_player = 'X'
    
    print("=== Tic Tac Toe ===")
    print("Players alternate turns (X and O)")
    print("Enter row and column numbers (0-2)")
    
    while True:
        display_board(board)
        
        # Get player input
        row, col = get_player_input(current_player)
        
        # Validate move
        if not is_valid_move(board, row, col):
            print("Invalid move! Cell is already occupied or out of bounds. Try again.")
            continue
        
        # Update board
        make_move(board, row, col, current_player)
        
        # Check for winner
        if check_winner(board, current_player):
            display_board(board)
            print(f"🎉 Player {current_player} wins!")
            break
        
        # Check for draw
        if is_board_full(board):
            display_board(board)
            print("It's a draw!")
            break
        
        # Switch player
        current_player = 'O' if current_player == 'X' else 'X'

if __name__ == "__main__":
    play_game()
    
    # Option to play again
    while input("\nPlay again? (y/n): ").lower() == 'y':
        play_game()
    
    print("Thanks for playing!")
