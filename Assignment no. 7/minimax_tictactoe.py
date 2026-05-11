"""
Minimax Algorithm for Tic Tac Toe
AI player using minimax with alpha-beta pruning for optimal play
"""

import time
from typing import Tuple, List, Optional

class TicTacToeMinmax:
    """Tic Tac Toe game with Minimax AI"""
    
    def __init__(self):
        """Initialize game"""
        self.board = [' ' for _ in range(9)]  # 3x3 board
        self.human = 'X'
        self.ai = 'O'
        self.empty = ' '
        
    def print_board(self):
        """Print current board state"""
        print("\n")
        for i in range(3):
            row = []
            for j in range(3):
                idx = i * 3 + j
                cell = self.board[idx] if self.board[idx] != ' ' else str(idx)
                row.append(cell)
            print(f" {row[0]} | {row[1]} | {row[2]} ")
            if i < 2:
                print("-----------")
        print("\n")
    
    def is_winner(self, player: str) -> bool:
        """Check if player has won"""
        winning_combinations = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],  # rows
            [0, 3, 6], [1, 4, 7], [2, 5, 8],  # columns
            [0, 4, 8], [2, 4, 6]              # diagonals
        ]
        
        for combo in winning_combinations:
            if all(self.board[i] == player for i in combo):
                return True
        return False
    
    def is_board_full(self) -> bool:
        """Check if board is full"""
        return ' ' not in self.board
    
    def get_empty_positions(self) -> List[int]:
        """Get all empty positions"""
        return [i for i, cell in enumerate(self.board) if cell == ' ']
    
    def evaluate(self) -> int:
        """Evaluate board position"""
        if self.is_winner(self.ai):
            return 10  # AI wins
        elif self.is_winner(self.human):
            return -10  # Human wins
        else:
            return 0  # Draw
    
    def minimax(self, depth: int = 0, is_maximizing: bool = True, 
                alpha: int = float('-inf'), beta: int = float('inf')) -> int:
        """
        Minimax algorithm with alpha-beta pruning
        Returns the best score for the current position
        """
        # Check terminal states
        if self.is_winner(self.ai):
            return 10 - depth  # Prefer faster wins
        if self.is_winner(self.human):
            return depth - 10  # Prefer slower losses
        if self.is_board_full():
            return 0
        
        if is_maximizing:
            # AI's turn - maximize score
            max_eval = float('-inf')
            for position in self.get_empty_positions():
                self.board[position] = self.ai
                eval_score = self.minimax(depth + 1, False, alpha, beta)
                self.board[position] = ' '
                
                max_eval = max(max_eval, eval_score)
                alpha = max(alpha, eval_score)
                
                # Alpha-beta pruning
                if beta <= alpha:
                    break
            
            return max_eval
        else:
            # Human's turn - minimize score
            min_eval = float('inf')
            for position in self.get_empty_positions():
                self.board[position] = self.human
                eval_score = self.minimax(depth + 1, True, alpha, beta)
                self.board[position] = ' '
                
                min_eval = min(min_eval, eval_score)
                beta = min(beta, eval_score)
                
                # Alpha-beta pruning
                if beta <= alpha:
                    break
            
            return min_eval
    
    def find_best_move(self) -> int:
        """Find best move for AI using minimax"""
        best_score = float('-inf')
        best_move = None
        
        for position in self.get_empty_positions():
            self.board[position] = self.ai
            score = self.minimax(0, False)
            self.board[position] = ' '
            
            if score > best_score:
                best_score = score
                best_move = position
        
        return best_move
    
    def play_game(self):
        """Play interactive game"""
        print("="*60)
        print("TIC TAC TOE - MINIMAX AI")
        print("="*60)
        print("You are X, AI is O")
        print("Positions are numbered 0-8:")
        print(" 0 | 1 | 2 ")
        print("-----------")
        print(" 3 | 4 | 5 ")
        print("-----------")
        print(" 6 | 7 | 8 ")
        
        self.board = [' ' for _ in range(9)]
        game_over = False
        move_count = 0
        
        while not game_over:
            self.print_board()
            
            # Human move
            while True:
                try:
                    pos = int(input("Enter your move (0-8): "))
                    if 0 <= pos <= 8 and self.board[pos] == ' ':
                        self.board[pos] = self.human
                        break
                    else:
                        print("Invalid move! Position already occupied or out of range.")
                except ValueError:
                    print("Invalid input! Please enter a number 0-8.")
            
            move_count += 1
            
            # Check if human won
            if self.is_winner(self.human):
                self.print_board()
                print("✓ You won!")
                game_over = True
                break
            
            # Check for draw
            if self.is_board_full():
                self.print_board()
                print("Game is a Draw!")
                game_over = True
                break
            
            # AI move
            print("AI is thinking...")
            start_time = time.time()
            best_move = self.find_best_move()
            elapsed = time.time() - start_time
            
            self.board[best_move] = self.ai
            print(f"AI moves to position {best_move} (computed in {elapsed:.3f}s)")
            move_count += 1
            
            # Check if AI won
            if self.is_winner(self.ai):
                self.print_board()
                print("✗ AI won!")
                game_over = True
                break
            
            # Check for draw
            if self.is_board_full():
                self.print_board()
                print("Game is a Draw!")
                game_over = True
                break
        
        print("="*60)
    
    def analyze_position(self):
        """Analyze starting position"""
        print("="*60)
        print("POSITION ANALYSIS - MINIMAX AI")
        print("="*60)
        print("\nAnalyzing starting position with Minimax:")
        print("(Using minimax to determine if first player can force a win)\n")
        
        self.board = [' ' for _ in range(9)]
        score = self.minimax()
        
        print(f"Minimax Score: {score}")
        if score == 0:
            print("Result: The game should end in a DRAW with optimal play")
        elif score > 0:
            print("Result: AI (second player) can force a WIN")
        else:
            print("Result: Human (first player) can force a WIN")
        print("="*60)


def main():
    """Run Tic Tac Toe game"""
    game = TicTacToeMinmax()
    
    print("\n--- Game Analysis ---\n")
    game.analyze_position()
    
    print("\n--- Interactive Game ---\n")
    while True:
        game.play_game()
        
        play_again = input("\nPlay again? (yes/no): ").strip().lower()
        if play_again not in ['yes', 'y']:
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
