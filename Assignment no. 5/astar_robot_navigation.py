"""
A* Algorithm - Robot Navigation Problem
Combines actual distance traveled with heuristic estimate for optimal pathfinding
"""

import heapq
import math
import time

class AStarRobotNavigation:
    """A* Algorithm for Robot Navigation"""
    
    def __init__(self, grid, start, goal):
        self.grid = grid
        self.start = start
        self.goal = goal
        self.rows = len(grid)
        self.cols = len(grid[0]) if grid else 0
        self.open_set = []
        self.closed_set = set()
        self.g_score = {start: 0}
        self.f_score = {start: self.heuristic(start)}
        self.parent = {start: None}
        
    def heuristic(self, pos):
        """Euclidean distance heuristic"""
        dx = pos[0] - self.goal[0]
        dy = pos[1] - self.goal[1]
        return math.sqrt(dx*dx + dy*dy)
    
    def get_neighbors(self, pos):
        """Get valid neighboring positions with costs"""
        neighbors = []
        x, y = pos
        
        # 8 directions with different costs
        directions = [
            ((-1, 0), 1.0),     # up
            ((1, 0), 1.0),      # down
            ((0, -1), 1.0),     # left
            ((0, 1), 1.0),      # right
            ((-1, -1), 1.414),  # diagonal up-left
            ((-1, 1), 1.414),   # diagonal up-right
            ((1, -1), 1.414),   # diagonal down-left
            ((1, 1), 1.414)     # diagonal down-right
        ]
        
        for (dx, dy), cost in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < self.rows and 0 <= ny < self.cols and self.grid[nx][ny] == 0:
                neighbors.append(((nx, ny), cost))
        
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
        print("A* ALGORITHM - ROBOT NAVIGATION")
        print("="*60)
        print(f"Grid Size: {self.rows}x{self.cols}")
        print(f"Start: {self.start}, Goal: {self.goal}\n")
        
        counter = 0
        heapq.heappush(
            self.open_set,
            (self.f_score[self.start], counter, self.start)
        )
        
        while self.open_set:
            _, _, current = heapq.heappop(self.open_set)
            counter += 1
            
            if current == self.goal:
                end_time = time.time()
                path = self.reconstruct_path(current)
                
                print("✓ PATH FOUND!")
                print(f"Path Length: {len(path) - 1} steps")
                print(f"Total Distance: {self.g_score[current]:.2f} units")
                print(f"Nodes Explored: {len(self.closed_set)}")
                print(f"Time Elapsed: {end_time - start_time:.4f} seconds\n")
                
                self.print_grid_with_path(path)
                print(f"Optimal Path: {' -> '.join(str(p) for p in path)}")
                print("="*60)
                return True
            
            if current in self.closed_set:
                continue
            
            self.closed_set.add(current)
            
            for neighbor, cost in self.get_neighbors(current):
                if neighbor in self.closed_set:
                    continue
                
                tentative_g = self.g_score[current] + cost
                
                if neighbor not in self.g_score or tentative_g < self.g_score[neighbor]:
                    self.parent[neighbor] = current
                    self.g_score[neighbor] = tentative_g
                    self.f_score[neighbor] = tentative_g + self.heuristic(neighbor)
                    heapq.heappush(
                        self.open_set,
                        (self.f_score[neighbor], counter, neighbor)
                    )
        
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
    """Test A* for Robot Navigation"""
    
    print("\n--- Test Case 1: 5x5 Grid ---\n")
    grid1 = [
        [0, 0, 0, 0, 0],
        [0, 1, 1, 0, 0],
        [0, 0, 0, 0, 1],
        [1, 1, 0, 1, 0],
        [0, 0, 0, 0, 0]
    ]
    robot1 = AStarRobotNavigation(grid1, (0, 0), (4, 4))
    robot1.search()
    
    print("\n--- Test Case 2: 8x8 Grid with Complex Obstacles ---\n")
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
    robot2 = AStarRobotNavigation(grid2, (0, 0), (7, 7))
    robot2.search()


if __name__ == "__main__":
    main()
