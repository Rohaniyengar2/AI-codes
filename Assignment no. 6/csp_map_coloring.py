"""
Constraint Satisfaction Algorithm - Map Coloring Problem
Color a map with minimum colors such that no adjacent regions have same color
Uses backtracking with constraint propagation
"""

import time
from typing import Dict, List, Set

class MapColoringCSP:
    """Solve map coloring problem using Constraint Satisfaction"""
    
    def __init__(self, regions: List[str], adjacencies: Dict[str, List[str]], colors: List[str]):
        """
        regions: list of region names
        adjacencies: dict mapping region to list of adjacent regions
        colors: list of available colors
        """
        self.regions = regions
        self.adjacencies = adjacencies
        self.colors = colors
        self.assignment = {}
        self.domain = {region: set(colors) for region in regions}
        
    def is_consistent(self, region: str, color: str) -> bool:
        """Check if assigning color to region is consistent"""
        # Check all adjacent regions
        for adjacent_region in self.adjacencies.get(region, []):
            if adjacent_region in self.assignment:
                if self.assignment[adjacent_region] == color:
                    return False
        return True
    
    def select_unassigned_variable(self) -> str:
        """
        Select next variable to assign using Minimum Remaining Values (MRV) heuristic
        Choose the variable with fewest legal values remaining
        """
        unassigned = [r for r in self.regions if r not in self.assignment]
        
        if not unassigned:
            return None
        
        # MRV heuristic: select region with smallest domain
        return min(unassigned, key=lambda r: len(self.domain[r]))
    
    def order_domain_values(self, region: str) -> List[str]:
        """
        Order domain values using Least Constraining Value (LCV) heuristic
        Return colors ordered by how many constraints they impose on neighbors
        """
        values_with_constraints = []
        
        for color in self.domain[region]:
            constraint_count = 0
            # Count how many adjacent regions would be constrained
            for adjacent in self.adjacencies.get(region, []):
                if adjacent not in self.assignment:
                    # If assigning this color, it would reduce adjacent's domain
                    if color in self.domain[adjacent]:
                        constraint_count += 1
            values_with_constraints.append((constraint_count, color))
        
        # Return colors ordered by least constraints first
        return [color for _, color in sorted(values_with_constraints)]
    
    def inference(self, region: str, color: str) -> bool:
        """
        Constraint propagation: reduce domains of neighbors
        Returns False if domain wipeout occurs
        """
        # Remove color from domains of adjacent regions
        inferences = {}
        for adjacent in self.adjacencies.get(region, []):
            if adjacent not in self.assignment:
                if color in self.domain[adjacent]:
                    inferences[adjacent] = self.domain[adjacent].copy()
                    self.domain[adjacent].discard(color)
                    
                    # If domain becomes empty, propagation failed
                    if not self.domain[adjacent]:
                        return False
        
        return True
    
    def backtrack(self) -> bool:
        """Backtracking with constraint satisfaction"""
        if len(self.assignment) == len(self.regions):
            return True  # All regions assigned
        
        # Select unassigned region using MRV heuristic
        region = self.select_unassigned_variable()
        
        if region is None:
            return False
        
        # Order domain values using LCV heuristic
        for color in self.order_domain_values(region):
            if self.is_consistent(region, color):
                # Save domain states for backtracking
                old_domains = {r: d.copy() for r, d in self.domain.items()}
                
                self.assignment[region] = color
                
                # Apply constraint propagation
                if self.inference(region, color):
                    if self.backtrack():
                        return True
                
                # Restore domain states
                self.domain = old_domains
                del self.assignment[region]
        
        return False
    
    def solve(self) -> bool:
        """Solve the map coloring problem"""
        start_time = time.time()
        
        print("="*60)
        print("MAP COLORING PROBLEM - CONSTRAINT SATISFACTION")
        print("="*60)
        print(f"Regions: {self.regions}")
        print(f"Colors Available: {self.colors}")
        print(f"Number of Colors: {len(self.colors)}\n")
        
        success = self.backtrack()
        end_time = time.time()
        
        if success:
            print("✓ SOLUTION FOUND!\n")
            self.print_solution()
        else:
            print("✗ No solution found with given colors!")
        
        print(f"Time Elapsed: {end_time - start_time:.4f} seconds")
        print("="*60)
        
        return success
    
    def print_solution(self):
        """Print the solution"""
        colors_used = set(self.assignment.values())
        
        print(f"Colors Used: {len(colors_used)}")
        print(f"Color Assignment:")
        for region in sorted(self.regions):
            print(f"  {region}: {self.assignment[region]}")
        
        print(f"\nVerification:")
        valid = True
        for region in self.regions:
            color = self.assignment[region]
            for adjacent in self.adjacencies.get(region, []):
                if self.assignment[adjacent] == color:
                    print(f"  ✗ ERROR: {region} and {adjacent} have same color!")
                    valid = False
        
        if valid:
            print(f"  ✓ All constraints satisfied!")


def main():
    """Test map coloring solver"""
    
    print("\n--- Test Case 1: Australia Map (3 colors) ---\n")
    
    australia_regions = ['WA', 'NT', 'SA', 'Q', 'NSW', 'V', 'T']
    australia_adjacencies = {
        'WA': ['NT', 'SA'],
        'NT': ['WA', 'SA', 'Q'],
        'SA': ['WA', 'NT', 'Q', 'NSW', 'V'],
        'Q': ['NT', 'SA', 'NSW'],
        'NSW': ['SA', 'Q', 'V'],
        'V': ['SA', 'NSW'],
        'T': []  # Tasmania has no adjacent regions
    }
    australia_colors = ['Red', 'Green', 'Blue']
    
    australia_map = MapColoringCSP(australia_regions, australia_adjacencies, australia_colors)
    australia_map.solve()
    
    print("\n--- Test Case 2: USA Map (4 colors) ---\n")
    
    usa_regions = ['WA', 'OR', 'CA', 'ID', 'NV', 'UT', 'AZ', 'MT', 'WY', 'CO', 'NM']
    usa_adjacencies = {
        'WA': ['OR', 'ID'],
        'OR': ['WA', 'CA', 'ID', 'NV'],
        'CA': ['OR', 'NV', 'AZ'],
        'ID': ['WA', 'OR', 'NV', 'UT', 'WY', 'MT'],
        'MT': ['ID', 'WY'],
        'NV': ['OR', 'CA', 'ID', 'UT', 'AZ'],
        'UT': ['ID', 'NV', 'WY', 'CO', 'AZ'],
        'WY': ['ID', 'MT', 'UT', 'CO'],
        'CO': ['WY', 'UT', 'NM'],
        'AZ': ['CA', 'NV', 'UT', 'NM'],
        'NM': ['CO', 'AZ']
    }
    usa_colors = ['Red', 'Green', 'Blue', 'Yellow']
    
    usa_map = MapColoringCSP(usa_regions, usa_adjacencies, usa_colors)
    usa_map.solve()


if __name__ == "__main__":
    main()
