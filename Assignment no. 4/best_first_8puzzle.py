"""
Best First Search Algorithm - 8 Puzzle Problem
Uses a greedy heuristic to explore the most promising nodes first
"""

import heapq
from collections import defaultdict
import time

class BestFirstSearch8Puzzle:
    """Best First Search for 8 Puzzle Problem"""
    
    def __init__(self, initial_state, goal_state=None):
        self.initial_state = tuple(initial_state)
        self.goal_state = tuple(goal_state) if goal_state else (0, 1, 2, 3, 4, 5, 6, 7, 8)
        self.open_set = []
        self.closed_set = set()
        self.parent = {}
        
    def heuristic(self, state):
        """Manhattan distance heuristic"""
        distance = 0
        for i in range(9):
            if state[i] != 0:
                current_pos = i
                goal_pos = self.goal_state.index(state[i])
                distance += abs(current_pos // 3 - goal_pos // 3) + abs(current_pos % 3 - goal_pos % 3)
        return distance
    
    def get_neighbors(self, state):
        """Get all valid neighbor states"""
        neighbors = []
        state_list = list(state)
        empty_idx = state.index(0)
        empty_row, empty_col = empty_idx // 3, empty_idx % 3
        
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        
        for dr, dc in directions:
            new_row, new_col = empty_row + dr, empty_col + dc
            if 0 <= new_row < 3 and 0 <= new_col < 3:
                new_idx = new_row * 3 + new_col
                new_state = state_list[:]
                new_state[empty_idx], new_state[new_idx] = new_state[new_idx], new_state[empty_idx]
                neighbors.append(tuple(new_state))
        
        return neighbors
    
    def reconstruct_path(self, node):
        """Reconstruct path from start to goal"""
        path = [node]
        while node in self.parent:
            node = self.parent[node]
            path.append(node)
        return list(reversed(path))
    
    def search(self):
        """Execute Best First Search"""
        start_time = time.time()
        
        print("="*60)
        print("BEST FIRST SEARCH - 8 PUZZLE PROBLEM")
        print("="*60)
        print(f"Initial State: {self.initial_state}")
        print(f"Goal State: {self.goal_state}\n")
        
        counter = 0
        heapq.heappush(self.open_set, (self.heuristic(self.initial_state), counter, self.initial_state))
        self.parent[self.initial_state] = None
        
        while self.open_set:
            _, _, current = heapq.heappop(self.open_set)
            counter += 1
            
            if current == self.goal_state:
                end_time = time.time()
                path = self.reconstruct_path(current)
                
                print("✓ GOAL FOUND!")
                print(f"Path Length: {len(path) - 1}")
                print(f"Nodes Explored: {len(self.closed_set)}")
                print(f"Time Elapsed: {end_time - start_time:.4f} seconds")
                print(f"\nPath to Goal:")
                for i, state in enumerate(path):
                    print(f"Step {i}:")
                    self.print_state(state)
                print("="*60)
                return True
            
            if current in self.closed_set:
                continue
            
            self.closed_set.add(current)
            
            for neighbor in self.get_neighbors(current):
                if neighbor not in self.closed_set:
                    if neighbor not in self.parent:
                        self.parent[neighbor] = current
                        h_value = self.heuristic(neighbor)
                        heapq.heappush(self.open_set, (h_value, counter, neighbor))
        
        print("✗ Goal not found!")
        print(f"Nodes Explored: {len(self.closed_set)}")
        print("="*60)
        return False
    
    def print_state(self, state):
        """Print puzzle in 3x3 format"""
        for i in range(3):
            row = []
            for j in range(3):
                val = state[i * 3 + j]
                row.append(str(val) if val != 0 else "*")
            print("  " + " | ".join(row))
        print()


def main():
    """Test Best First Search"""
    
    print("\n--- Test Case 1: Easy Problem ---\n")
    initial1 = [1, 2, 3, 4, 5, 6, 7, 8, 0]
    puzzle1 = BestFirstSearch8Puzzle(initial1)
    puzzle1.search()
    
    print("\n--- Test Case 2: Medium Problem ---\n")
    initial2 = [1, 2, 3, 4, 5, 6, 0, 7, 8]
    puzzle2 = BestFirstSearch8Puzzle(initial2)
    puzzle2.search()


if __name__ == "__main__":
    main()
