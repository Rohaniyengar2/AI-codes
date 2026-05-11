"""
Best First Search - Cities Distance Problem (Shortest Path)
Find shortest path between cities in a weighted graph
"""

import heapq
import time

class CitiesDistanceBFS:
    """Best First Search for Shortest Path in Cities"""
    
    def __init__(self, graph, start, goal):
        """
        graph: dictionary of cities with distances to neighbors
        start: starting city
        goal: destination city
        """
        self.graph = graph
        self.start = start
        self.goal = goal
        self.open_set = []
        self.closed_set = set()
        self.parent = {}
        self.distances = {city: float('inf') for city in graph}
        self.distances[start] = 0
        
    def straight_line_distance(self, city):
        """
        Heuristic: straight-line distance to goal
        In real scenarios, this would be precomputed or estimated
        """
        # Estimated distances to goal (can be replaced with actual coordinates)
        heuristic_values = {
            'A': 10, 'B': 7, 'C': 8, 'D': 9, 'E': 0,
            'F': 6, 'G': 5, 'H': 4, 'I': 3, 'J': 2,
            'Arad': 366, 'Sibiu': 253, 'Craiova': 160, 'Drobeta': 242,
            'Fagaras': 176, 'Giurgiu': 77, 'Lugoj': 244, 'Mehadia': 241,
            'Oradea': 380, 'Pitesti': 100, 'Rimnicu Vilcea': 193, 'Timisoara': 329,
            'Bucharest': 0, 'Urziceni': 80, 'Hirsova': 151, 'Eforie': 161, 'Vaslui': 199
        }
        return heuristic_values.get(city, 5)
    
    def get_neighbors(self, city):
        """Get neighboring cities with distances"""
        return self.graph.get(city, {})
    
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
        print("BEST FIRST SEARCH - CITIES DISTANCE (SHORTEST PATH)")
        print("="*60)
        print(f"Start: {self.start}, Goal: {self.goal}\n")
        
        counter = 0
        heapq.heappush(
            self.open_set,
            (self.straight_line_distance(self.start), counter, self.start)
        )
        self.parent[self.start] = None
        
        while self.open_set:
            h_value, _, current = heapq.heappop(self.open_set)
            counter += 1
            
            if current == self.goal:
                end_time = time.time()
                path = self.reconstruct_path(current)
                total_distance = self.distances[current]
                
                print("✓ PATH FOUND!")
                print(f"Path: {' -> '.join(path)}")
                print(f"Total Distance: {total_distance} units")
                print(f"Number of Hops: {len(path) - 1}")
                print(f"Nodes Explored: {len(self.closed_set)}")
                print(f"Time Elapsed: {end_time - start_time:.4f} seconds")
                print("="*60)
                return True
            
            if current in self.closed_set:
                continue
            
            self.closed_set.add(current)
            
            neighbors = self.get_neighbors(current)
            for neighbor, distance in neighbors.items():
                new_distance = self.distances[current] + distance
                
                if neighbor not in self.closed_set:
                    if new_distance < self.distances[neighbor]:
                        self.distances[neighbor] = new_distance
                        self.parent[neighbor] = current
                        h_value = new_distance + self.straight_line_distance(neighbor)
                        heapq.heappush(self.open_set, (h_value, counter, neighbor))
        
        print("✗ PATH NOT FOUND!")
        print(f"Nodes Explored: {len(self.closed_set)}")
        print("="*60)
        return False


def main():
    """Test Cities Distance Problem"""
    
    print("\n--- Test Case 1: Simple 5-City Network ---\n")
    
    # Simple graph
    graph1 = {
        'A': {'B': 4, 'C': 2},
        'B': {'A': 4, 'D': 5, 'E': 10},
        'C': {'A': 2, 'D': 8, 'E': 6},
        'D': {'B': 5, 'C': 8, 'E': 2},
        'E': {'B': 10, 'C': 6, 'D': 2}
    }
    
    cities1 = CitiesDistanceBFS(graph1, 'A', 'E')
    cities1.search()
    
    print("\n--- Test Case 2: Romania Road Network (Famous Example) ---\n")
    
    # Romania graph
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
    
    cities2 = CitiesDistanceBFS(graph2, 'Arad', 'Bucharest')
    cities2.search()


if __name__ == "__main__":
    main()
