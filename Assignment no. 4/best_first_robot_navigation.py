"""
Best First Search - Robot Navigation Problem
Robot navigates from start to goal position in a grid with obstacles
"""

import heapq
from collections import defaultdict
import time

class RobotNavigationBFS:
    """Best First Search for Robot Navigation"""
    
    def __init__(self, grid, start, goal):
        """
        grid: 2D list where 0=empty, 1=obstacle
        start: (x, y) tuple
        goal: (x, y) tuple
        """
        self.grid = grid
        self.start = start
        self.goal = goal
        self.rows = len(grid)
        self.cols = len(grid[0]) if grid else 0
        self.open_set = []
        self.closed_set = set()
        self.parent = {}
        
    def heuristic(self, pos):
        """Euclidean distance heuristic"""
        return ((pos[0] - self.goal[0])**2 + (pos[1] - self.goal[1])**2)**0.5
    
    def get_neighbors(self, pos):
        """Get valid neighboring positions (8-directional movement)"""
        neighbors = []
        x, y = pos
        
        # 8 directions: up, down, left, right, and 4 diagonals
        directions = [
            (-1, 0), (1, 0), (0, -1), (0, 1),  # orthogonal
            (-1, -1), (-1, 1), (1, -1), (1, 1)  # diagonal
        ]
        
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < self.rows and 0 <= ny < self.cols and self.grid[nx][ny] == 0:
                neighbors.append((nx, ny))
        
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
        print("BEST FIRST SEARCH - ROBOT NAVIGATION")
        print("="*60)
        print(f"Grid Size: {self.rows}x{self.cols}")
        print(f"Start: {self.start}, Goal: {self.goal}\n")
        
        counter = 0
        heapq.heappush(self.open_set, (self.heuristic(self.start), counter, self.start))
        self.parent[self.start] = None
        
        while self.open_set:
            _, _, current = heapq.heappop(self.open_set)
            counter += 1
            
            if current == self.goal:
                end_time = time.time()
                path = self.reconstruct_path(current)
                
                print("✓ PATH FOUND!")
                print(f"Path Length: {len(path) - 1} steps")
                print(f"Nodes Explored: {len(self.closed_set)}")
                print(f"Time Elapsed: {end_time - start_time:.4f} seconds\n")
                
                self.print_grid_with_path(path)
                print(f"Optimal Path: {' -> '.join(str(p) for p in path)}")
                print("="*60)
                return True
            
            if current in self.closed_set:
                continue
            
            self.closed_set.add(current)
            
            for neighbor in self.get_neighbors(current):
                if neighbor not in self.closed_set and neighbor not in self.parent:
                    self.parent[neighbor] = current
                    h_value = self.heuristic(neighbor)
                    heapq.heappush(self.open_set, (h_value, counter, neighbor))
        
        print("✗ PATH NOT FOUND!")
        print(f"Nodes Explored: {len(self.closed_set)}")
        print("="*60)
        return False
    
    def print_grid_with_path(self, path):
        """Print grid with path marked"""
        path_set = set(path)
        for i in range(self.rows):
            for j in range(self.cols):
                if (i, j) == self.start:
                    print("S", end=" ")
                elif (i, j) == self.goal:
                    print("G", end=" ")
                elif (i, j) in path_set:
                    print("*", end=" ")
                elif self.grid[i][j] == 1:
                    print("#", end=" ")
                else:
                    print(".", end=" ")
            print()
        print()


def main():
    """Test Robot Navigation"""
    
    print("\n--- Test Case 1: Simple 5x5 Grid ---\n")
    grid1 = [
        [0, 0, 0, 0, 0],
        [0, 1, 1, 0, 0],
        [0, 0, 0, 0, 1],
        [1, 1, 0, 1, 0],
        [0, 0, 0, 0, 0]
    ]
    robot1 = RobotNavigationBFS(grid1, (0, 0), (4, 4))
    robot1.search()
    
    print("\n--- Test Case 2: Larger 8x8 Grid ---\n")
    grid2 = [
        [0, 0, 1, 0, 0, 0, 0, 0],
        [0, 1, 0, 0, 1, 0, 1, 0],
        [0, 0, 0, 1, 0, 0, 0, 0],
        [1, 0, 1, 0, 0, 1, 0, 0],
        [0, 0, 0, 0, 1, 0, 0, 1],
        [0, 1, 0, 0, 0, 0, 1, 0],
        [0, 0, 0, 1, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 1, 0, 0]
    ]
    robot2 = RobotNavigationBFS(grid2, (0, 0), (7, 7))
    robot2.search()


if __name__ == "__main__":
    main()
