"""
Constraint Satisfaction Algorithm - Crossword Puzzle
Solve crossword puzzles using backtracking and constraint propagation
"""

import time
from typing import List, Dict, Tuple, Set

class CrosswordCSP:
    """Solve crossword puzzles using Constraint Satisfaction"""
    
    def __init__(self, grid: List[List[str]], word_list: List[str], clues: Dict[str, str] = None):
        """
        grid: 2D grid with '#' for blocked, numbers for clue positions, '.' for empty
        word_list: list of valid words
        clues: dictionary of clue positions to clue text
        """
        self.grid = grid
        self.word_list = word_list
        self.clues = clues or {}
        self.rows = len(grid)
        self.cols = len(grid[0]) if grid else 0
        self.slots = self.find_slots()
        self.assignment = {}
        self.solutions = []
        
    def find_slots(self) -> List[Tuple[str, List[Tuple[int, int]]]]:
        """Find all empty slots (horizontal and vertical) in the grid"""
        slots = []
        visited = set()
        
        # Find horizontal slots
        for i in range(self.rows):
            j = 0
            while j < self.cols:
                if self.grid[i][j] != '#':
                    # Start of a slot
                    slot_positions = []
                    while j < self.cols and self.grid[i][j] != '#':
                        slot_positions.append((i, j))
                        j += 1
                    
                    if len(slot_positions) > 1:  # Only consider slots with length > 1
                        slot_key = f"H_{i}_{slot_positions[0][1]}"
                        if slot_key not in visited:
                            slots.append(('H', slot_positions, len(slot_positions)))
                            visited.add(slot_key)
                else:
                    j += 1
        
        # Find vertical slots
        for j in range(self.cols):
            i = 0
            while i < self.rows:
                if self.grid[i][j] != '#':
                    # Start of a slot
                    slot_positions = []
                    while i < self.rows and self.grid[i][j] != '#':
                        slot_positions.append((i, j))
                        i += 1
                    
                    if len(slot_positions) > 1:  # Only consider slots with length > 1
                        slot_key = f"V_{slot_positions[0][0]}_{j}"
                        if slot_key not in visited:
                            slots.append(('V', slot_positions, len(slot_positions)))
                            visited.add(slot_key)
                else:
                    i += 1
        
        return slots
    
    def get_matching_words(self, length: int, constraints: Dict[int, str] = None) -> List[str]:
        """Get words matching length and letter constraints"""
        matching = []
        constraints = constraints or {}
        
        for word in self.word_list:
            if len(word) != length:
                continue
            
            # Check constraints
            valid = True
            for position, letter in constraints.items():
                if position >= len(word) or word[position].lower() != letter.lower():
                    valid = False
                    break
            
            if valid:
                matching.append(word.lower())
        
        return matching
    
    def is_consistent(self, slot_idx: int, word: str) -> bool:
        """Check if assigning word to slot is consistent with current assignment"""
        direction, positions, length = self.slots[slot_idx]
        
        # Check intersecting slots
        for pos_idx, (row, col) in enumerate(positions):
            # Find intersecting slots
            for other_idx, (other_dir, other_positions, other_length) in enumerate(self.slots):
                if other_idx == slot_idx:
                    continue
                
                # Check if they intersect
                for other_pos_idx, (other_row, other_col) in enumerate(other_positions):
                    if row == other_row and col == other_col:
                        # They intersect
                        if other_idx in self.assignment:
                            other_word = self.assignment[other_idx]
                            if other_word[other_pos_idx] != word[pos_idx]:
                                return False
        
        return True
    
    def solve_backtracking(self, slot_idx: int = 0) -> bool:
        """Solve using backtracking"""
        if slot_idx == len(self.slots):
            return True
        
        direction, positions, length = self.slots[slot_idx]
        
        # Get constraints from already assigned intersecting slots
        constraints = {}
        for pos_idx, (row, col) in enumerate(positions):
            for other_idx in range(slot_idx):
                other_dir, other_positions, other_length = self.slots[other_idx]
                if (row, col) in other_positions:
                    other_pos_idx = other_positions.index((row, col))
                    other_word = self.assignment[other_idx]
                    constraints[pos_idx] = other_word[other_pos_idx]
        
        # Get matching words
        matching_words = self.get_matching_words(length, constraints)
        
        for word in matching_words:
            if self.is_consistent(slot_idx, word):
                self.assignment[slot_idx] = word
                
                if self.solve_backtracking(slot_idx + 1):
                    return True
                
                del self.assignment[slot_idx]
        
        return False
    
    def solve(self) -> bool:
        """Solve the crossword puzzle"""
        start_time = time.time()
        
        print("="*60)
        print("CROSSWORD PUZZLE - CONSTRAINT SATISFACTION")
        print("="*60)
        print(f"Grid Size: {self.rows}x{self.cols}")
        print(f"Vocabulary: {len(self.word_list)} words")
        print(f"Slots to fill: {len(self.slots)}\n")
        
        found = self.solve_backtracking()
        end_time = time.time()
        
        if found:
            print("✓ SOLUTION FOUND!\n")
            self.print_solution()
        else:
            print("✗ No solution found!")
        
        print(f"Time Elapsed: {end_time - start_time:.4f} seconds")
        print("="*60)
        
        return found
    
    def print_solution(self):
        """Print the solved crossword"""
        grid = [row[:] for row in self.grid]
        
        # Fill in the solution
        for slot_idx, word in self.assignment.items():
            direction, positions, _ = self.slots[slot_idx]
            for pos_idx, (row, col) in enumerate(positions):
                grid[row][col] = word[pos_idx].upper()
        
        # Print grid
        for row in grid:
            print(' '.join(row))
        
        print("\nWords Used:")
        for slot_idx, word in sorted(self.assignment.items()):
            direction, positions, _ = self.slots[slot_idx]
            print(f"{direction}_{positions[0]}: {word.upper()}")


def main():
    """Test crossword solver"""
    
    print("\n--- Test Case 1: Simple 5x5 Crossword ---\n")
    
    # Simple crossword grid
    grid1 = [
        ['1', '.', '.', '.', '2'],
        ['#', '.', '#', '.', '#'],
        ['3', '.', '.', '.', '4'],
        ['#', '.', '#', '.', '#'],
        ['5', '.', '.', '.', '6']
    ]
    
    # Word list
    words1 = ['cat', 'dog', 'bat', 'rat', 'ant', 'net', 'set', 'wet', 'zen', 'ten',
              'fat', 'mat', 'sat', 'pat', 'hat', 'ape', 'age', 'ace', 'ate', 'owe']
    
    crossword1 = CrosswordCSP(grid1, words1)
    crossword1.solve()
    
    print("\n--- Test Case 2: Simpler 3x3 Crossword ---\n")
    
    grid2 = [
        ['1', '.', '2'],
        ['#', '.', '#'],
        ['3', '.', '4']
    ]
    
    words2 = ['cat', 'dog', 'bat', 'rat', 'ant', 'net', 'set']
    
    crossword2 = CrosswordCSP(grid2, words2)
    crossword2.solve()


if __name__ == "__main__":
    main()
