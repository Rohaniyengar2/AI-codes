"""
Hill Climbing Algorithm to solve the 8 Puzzle Problem
A local search algorithm that always moves towards the state with lowest cost (heuristic value)
"""

import heapq
from collections import deque
import time

class EightPuzzle:
    """8 Puzzle problem using Hill Climbing"""
    
    def __init__(self, initial_state, goal_state=None):
        """
        Initialize the puzzle
        initial_state: list of 9 numbers (0 represents empty space)
        goal_state: target configuration
        """
        self.initial_state = tuple(initial_state)
        self.goal_state = tuple(goal_state) if goal_state else (0, 1, 2, 3, 4, 5, 6, 7, 8)
        self.moves = []
        self.explored = set()
        
    def heuristic(self, state):
        """
        Manhattan distance heuristic
        Sum of distances of tiles from their goal positions
        """
        distance = 0
        for i in range(9):
            if state[i] != 0:  # Skip empty space
                current_pos = i
                goal_pos = self.goal_state.index(state[i])
                distance += abs(current_pos // 3 - goal_pos // 3) + abs(current_pos % 3 - goal_pos % 3)
        return distance
    
    def get_neighbors(self, state):
        """Get all possible neighbor states"""
        neighbors = []
        state_list = list(state)
        empty_idx = state.index(0)
        empty_row, empty_col = empty_idx // 3, empty_idx % 3
        
        # Define possible moves: up, down, left, right
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        
        for dr, dc in directions:
            new_row, new_col = empty_row + dr, empty_col + dc
            if 0 <= new_row < 3 and 0 <= new_col < 3:
                new_idx = new_row * 3 + new_col
                # Swap empty space with tile
                new_state = state_list[:]
                new_state[empty_idx], new_state[new_idx] = new_state[new_idx], new_state[empty_idx]
                neighbors.append(tuple(new_state))
        
        return neighbors
    
    def hill_climbing(self):
        """
        Hill Climbing algorithm - greedy local search
        Always moves to the neighbor with lowest heuristic value
        """
        current = self.initial_state
        current_cost = self.heuristic(current)
        self.explored.add(current)
        iterations = 0
        start_time = time.time()
        
        print(f"Initial State: {current}")
        print(f"Goal State: {self.goal_state}")
        print(f"Initial Heuristic Value: {current_cost}\n")
        
        while current != self.goal_state and current_cost > 0:
            iterations += 1
            neighbors = self.get_neighbors(current)
            
            # Find the neighbor with the lowest heuristic value
            best_neighbor = None
            best_cost = current_cost
            
            for neighbor in neighbors:
                if neighbor not in self.explored:
                    neighbor_cost = self.heuristic(neighbor)
                    if neighbor_cost < best_cost:
                        best_cost = neighbor_cost
                        best_neighbor = neighbor
            
            # If no better neighbor found, we're stuck at local maximum
            if best_neighbor is None:
                print(f"Local Maximum reached at iteration {iterations}")
                print(f"Current State: {current}")
                print(f"Heuristic Value: {current_cost}")
                break
            
            self.explored.add(best_neighbor)
            current = best_neighbor
            current_cost = best_cost
            
            if iterations % 5 == 0:
                print(f"Iteration {iterations}: Cost = {current_cost}")
                self.print_state(current)
        
        end_time = time.time()
        elapsed_time = end_time - start_time
        
        print(f"\n{'='*50}")
        if current == self.goal_state:
            print("✓ GOAL FOUND!")
        else:
            print("✗ Goal not found (stuck at local maximum)")
        print(f"Iterations: {iterations}")
        print(f"Nodes Explored: {len(self.explored)}")
        print(f"Final State: {current}")
        print(f"Time Elapsed: {elapsed_time:.4f} seconds")
        print(f"{'='*50}")
        
        return current == self.goal_state
    
    def print_state(self, state):
        """Print the puzzle state in 3x3 format"""
        for i in range(3):
            row = []
            for j in range(3):
                val = state[i * 3 + j]
                row.append(str(val) if val != 0 else "*")
            print(" | ".join(row))
        print()


def main():
    """Test Hill Climbing with different puzzle configurations"""
    
    print("="*60)
    print("HILL CLIMBING ALGORITHM - 8 PUZZLE PROBLEM")
    print("="*60)
    
    # Test Case 1: Easy problem (few moves away from goal)
    print("\n--- Test Case 1: Easy Problem ---")
    initial1 = [1, 2, 3, 4, 5, 6, 7, 8, 0]
    puzzle1 = EightPuzzle(initial1)
    puzzle1.hill_climbing()
    
    # Test Case 2: Slightly harder problem
    print("\n\n--- Test Case 2: Medium Problem ---")
    initial2 = [1, 2, 3, 4, 5, 6, 0, 7, 8]
    puzzle2 = EightPuzzle(initial2)
    puzzle2.hill_climbing()
    
    # Test Case 3: Harder problem (local maxima likely)
    print("\n\n--- Test Case 3: Hard Problem ---")
    initial3 = [8, 7, 6, 5, 4, 3, 2, 1, 0]
    puzzle3 = EightPuzzle(initial3)
    puzzle3.hill_climbing()


if __name__ == "__main__":
    main()
