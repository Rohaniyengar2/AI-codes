"""
A* Algorithm - N Puzzle Problem
Uses both actual cost and heuristic for optimal pathfinding
"""

import heapq
import time

class AStarNPuzzle:
    """A* Algorithm for N Puzzle"""
    
    def __init__(self, initial_state, goal_state=None, n=3):
        self.initial_state = tuple(initial_state)
        self.goal_state = tuple(goal_state) if goal_state else tuple(range(n*n))
        self.n = n
        self.size = n * n
        self.open_set = []
        self.closed_set = set()
        self.g_score = {self.initial_state: 0}
        self.f_score = {self.initial_state: self.heuristic(self.initial_state)}
        self.parent = {self.initial_state: None}
        
    def heuristic(self, state):
        """Manhattan distance heuristic"""
        distance = 0
        for i in range(self.size):
            if state[i] != 0:
                current_pos = i
                goal_pos = state.index(state[i]) if self.goal_state.index(state[i]) == state[i] else self.goal_state.index(state[i])
                goal_pos = self.goal_state.index(state[i])
                distance += abs(current_pos // self.n - goal_pos // self.n) + abs(current_pos % self.n - goal_pos % self.n)
        return distance
    
    def get_neighbors(self, state):
        """Get all valid neighbor states"""
        neighbors = []
        state_list = list(state)
        empty_idx = state.index(0)
        empty_row, empty_col = empty_idx // self.n, empty_idx % self.n
        
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        
        for dr, dc in directions:
            new_row, new_col = empty_row + dr, empty_col + dc
            if 0 <= new_row < self.n and 0 <= new_col < self.n:
                new_idx = new_row * self.n + new_col
                new_state = state_list[:]
                new_state[empty_idx], new_state[new_idx] = new_state[new_idx], new_state[empty_idx]
                neighbors.append(tuple(new_state))
        
        return neighbors
    
    def reconstruct_path(self, node):
        """Reconstruct path from start to goal"""
        path = [node]
        while self.parent[node] is not None:
            node = self.parent[node]
            path.append(node)
        return list(reversed(path))
    
    def search(self):
        """Execute A* algorithm"""
        start_time = time.time()
        
        print("="*60)
        print(f"A* ALGORITHM - {self.n}x{self.n} PUZZLE PROBLEM")
        print("="*60)
        print(f"Initial State: {self.initial_state}")
        print(f"Goal State: {self.goal_state}\n")
        
        counter = 0
        heapq.heappush(
            self.open_set,
            (self.f_score[self.initial_state], counter, self.initial_state)
        )
        
        while self.open_set:
            _, _, current = heapq.heappop(self.open_set)
            counter += 1
            
            if current == self.goal_state:
                end_time = time.time()
                path = self.reconstruct_path(current)
                
                print("✓ GOAL FOUND!")
                print(f"Path Length: {len(path) - 1}")
                print(f"Cost (g-score): {self.g_score[current]}")
                print(f"Nodes Explored: {len(self.closed_set)}")
                print(f"Time Elapsed: {end_time - start_time:.4f} seconds\n")
                
                print("Path to Goal:")
                for i, state in enumerate(path):
                    print(f"Step {i}:")
                    self.print_state(state)
                
                print("="*60)
                return True
            
            if current in self.closed_set:
                continue
            
            self.closed_set.add(current)
            
            for neighbor in self.get_neighbors(current):
                if neighbor in self.closed_set:
                    continue
                
                tentative_g = self.g_score[current] + 1
                
                if neighbor not in self.g_score or tentative_g < self.g_score[neighbor]:
                    self.parent[neighbor] = current
                    self.g_score[neighbor] = tentative_g
                    self.f_score[neighbor] = tentative_g + self.heuristic(neighbor)
                    heapq.heappush(
                        self.open_set,
                        (self.f_score[neighbor], counter, neighbor)
                    )
        
        print("✗ Goal not found!")
        print(f"Nodes Explored: {len(self.closed_set)}")
        print("="*60)
        return False
    
    def print_state(self, state):
        """Print puzzle state"""
        for i in range(self.n):
            row = []
            for j in range(self.n):
                val = state[i * self.n + j]
                row.append(str(val) if val != 0 else "*")
            print("  " + " | ".join(row))
        print()


def main():
    """Test A* for N Puzzle"""
    
    print("\n--- Test Case 1: 3x3 Puzzle (Easy) ---\n")
    initial1 = [1, 2, 3, 4, 5, 6, 7, 8, 0]
    puzzle1 = AStarNPuzzle(initial1, n=3)
    puzzle1.search()
    
    print("\n--- Test Case 2: 3x3 Puzzle (Medium) ---\n")
    initial2 = [1, 2, 3, 4, 5, 6, 0, 7, 8]
    puzzle2 = AStarNPuzzle(initial2, n=3)
    puzzle2.search()
    
    print("\n--- Test Case 3: 3x3 Puzzle (Hard) ---\n")
    initial3 = [0, 1, 2, 3, 4, 5, 6, 7, 8]
    puzzle3 = AStarNPuzzle(initial3, n=3)
    puzzle3.search()


if __name__ == "__main__":
    main()
