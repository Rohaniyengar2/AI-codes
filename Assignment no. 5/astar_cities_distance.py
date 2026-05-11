"""
A* Algorithm - Cities Distance Problem (Shortest Path)
Combines actual distance traveled with heuristic estimate
"""

import heapq
import time

class AStarCitiesDistance:
    """A* Algorithm for Cities Distance Problem"""
    
    def __init__(self, graph, start, goal, coordinates=None):
        """
        graph: adjacency list with distances
        start: starting city
        goal: destination city
        coordinates: dict of city coordinates for better heuristic
        """
        self.graph = graph
        self.start = start
        self.goal = goal
        self.coordinates = coordinates or {}
        self.open_set = []
        self.closed_set = set()
        self.g_score = {start: 0}
        self.f_score = {start: self.heuristic(start)}
        self.parent = {start: None}
        
    def heuristic(self, city):
        """
        Heuristic function: estimate distance to goal
        If coordinates available, use Euclidean distance
        Otherwise use precomputed straight-line distances
        """
        if city in self.coordinates and self.goal in self.coordinates:
            x1, y1 = self.coordinates[city]
            x2, y2 = self.coordinates[self.goal]
            return ((x2-x1)**2 + (y2-y1)**2)**0.5
        
        # Fallback: precomputed heuristic values
        heuristic_values = {
            'Arad': 366, 'Sibiu': 253, 'Craiova': 160, 'Drobeta': 242,
            'Fagaras': 176, 'Giurgiu': 77, 'Lugoj': 244, 'Mehadia': 241,
            'Oradea': 380, 'Pitesti': 100, 'Rimnicu Vilcea': 193, 'Timisoara': 329,
            'Bucharest': 0, 'Urziceni': 80, 'Hirsova': 151, 'Eforie': 161, 'Vaslui': 199
        }
        return heuristic_values.get(city, 100)
    
    def get_neighbors(self, city):
        """Get neighboring cities with distances"""
        return self.graph.get(city, {})
    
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
        print("A* ALGORITHM - CITIES DISTANCE (SHORTEST PATH)")
        print("="*60)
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
                total_distance = self.g_score[current]
                
                print("✓ PATH FOUND!")
                print(f"Path: {' -> '.join(path)}")
                print(f"Total Distance: {total_distance} units")
                print(f"Number of Hops: {len(path) - 1}")
                print(f"Nodes Explored: {len(self.closed_set)}")
                print(f"Time Elapsed: {end_time - start_time:.4f} seconds\n")
                
                print("Detailed Route:")
                for i in range(len(path) - 1):
                    from_city = path[i]
                    to_city = path[i + 1]
                    distance = self.graph[from_city][to_city]
                    print(f"  {from_city} -> {to_city}: {distance} units")
                
                print("="*60)
                return True
            
            if current in self.closed_set:
                continue
            
            self.closed_set.add(current)
            
            neighbors = self.get_neighbors(current)
            for neighbor, distance in neighbors.items():
                if neighbor in self.closed_set:
                    continue
                
                tentative_g = self.g_score[current] + distance
                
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


def main():
    """Test A* for Cities Distance"""
    
    print("\n--- Test Case 1: Simple Network ---\n")
    
    graph1 = {
        'A': {'B': 4, 'C': 2},
        'B': {'A': 4, 'D': 5, 'E': 10},
        'C': {'A': 2, 'D': 8, 'E': 6},
        'D': {'B': 5, 'C': 8, 'E': 2},
        'E': {'B': 10, 'C': 6, 'D': 2}
    }
    
    cities1 = AStarCitiesDistance(graph1, 'A', 'E')
    cities1.search()
    
    print("\n--- Test Case 2: Romania Road Network ---\n")
    
    graph2 = {
        'Oradea': {'Neamt': 71, 'Sibiu': 151},
        'Neamt': {'Oradea': 71, 'Craiova': 120},
        'Craiova': {'Neamt': 120, 'Drobeta': 120, 'Rimnicu Vilcea': 146},
        'Drobeta': {'Craiova': 120, 'Mehadia': 75},
        'Sibiu': {'Oradea': 151, 'Arad': 140, 'Fagaras': 99, 'Rimnicu Vilcea': 80},
        'Rimnicu Vilcea': {'Craiova': 146, 'Sibiu': 80, 'Pitesti': 97},
        'Mehadia': {'Drobeta': 75, 'Lugoj': 70},
        'Lugoj': {'Mehadia': 70, 'Timisoara': 111},
        'Timisoara': {'Lugoj': 111, 'Arad': 118},
        'Arad': {'Sibiu': 140, 'Timisoara': 118, 'Giurgiu': 146},
        'Giurgiu': {'Arad': 146, 'Bucharest': 90},
        'Fagaras': {'Sibiu': 99, 'Bucharest': 211},
        'Pitesti': {'Rimnicu Vilcea': 97, 'Bucharest': 101},
        'Bucharest': {'Giurgiu': 90, 'Fagaras': 211, 'Pitesti': 101, 'Urziceni': 85},
        'Urziceni': {'Bucharest': 85, 'Vaslui': 142, 'Hirsova': 98},
        'Vaslui': {'Urziceni': 142, 'Iasi': 92},
        'Iasi': {'Vaslui': 92, 'Neamt': 87},
        'Hirsova': {'Urziceni': 98, 'Eforie': 86},
        'Eforie': {'Hirsova': 86}
    }
    
    cities2 = AStarCitiesDistance(graph2, 'Arad', 'Bucharest')
    cities2.search()


if __name__ == "__main__":
    main()
