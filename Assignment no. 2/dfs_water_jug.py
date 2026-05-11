"""
Water Jug Problem using Depth First Search (DFS)
Finds a path to reach target amount of water in either jug
"""


def get_next_states(state, m, n):
    """
    Generate all possible next states from current state
    
    Args:
        state: Current state (a, b) where a is water in jug1, b is water in jug2
        m: Capacity of jug1
        n: Capacity of jug2
    
    Returns:
        List of possible next states
    """
    a, b = state
    next_states = []
    
    # 1. Fill jug1
    next_states.append((m, b))
    
    # 2. Fill jug2
    next_states.append((a, n))
    
    # 3. Empty jug1
    next_states.append((0, b))
    
    # 4. Empty jug2
    next_states.append((a, 0))
    
    # 5. Pour jug1 -> jug2
    pour_amount = min(a, n - b)  # Pour as much as possible
    next_states.append((a - pour_amount, b + pour_amount))
    
    # 6. Pour jug2 -> jug1
    pour_amount = min(b, m - a)  # Pour as much as possible
    next_states.append((a + pour_amount, b - pour_amount))
    
    return next_states


def dfs_water_jug(m, n, d):
    """
    Solve Water Jug Problem using DFS
    
    Args:
        m: Capacity of jug1
        n: Capacity of jug2
        d: Target amount of water
    
    Returns:
        Path from initial state to goal state, or None if no solution
    """
    # Initial state
    initial_state = (0, 0)
    
    # Check if initial state is goal
    if initial_state[0] == d or initial_state[1] == d:
        return [initial_state]
    
    # Stack for DFS
    stack = [initial_state]
    
    # Set to track visited states
    visited = {initial_state}
    
    # Dictionary to store parent of each state for path reconstruction
    parent = {initial_state: None}
    
    # DFS
    while stack:
        current_state = stack.pop()
        
        # Generate all possible next states
        for next_state in get_next_states(current_state, m, n):
            # Skip if already visited
            if next_state in visited:
                continue
            
            # Mark as visited
            visited.add(next_state)
            
            # Store parent
            parent[next_state] = current_state
            
            # Check if goal reached
            if next_state[0] == d or next_state[1] == d:
                # Reconstruct path
                path = []
                state = next_state
                while state is not None:
                    path.append(state)
                    state = parent[state]
                path.reverse()
                return path
            
            # Add to stack
            stack.append(next_state)
    
    # No solution found
    return None


def print_solution(path):
    """Print the solution path"""
    if path is None:
        print("No solution found!")
        return
    
    print("Solution path:")
    for state in path:
        print(state)
    print(f"\nGoal reached in {len(path) - 1} steps")


def main():
    # Example input
    m = 5  # Capacity of jug1
    n = 4  # Capacity of jug2
    d = 3  # Target amount
    
    print(f"Water Jug Problem using DFS")
    print(f"Jug1 capacity: {m} liters")
    print(f"Jug2 capacity: {n} liters")
    print(f"Target: {d} liters")
    print("-" * 40)
    
    # Solve using DFS
    path = dfs_water_jug(m, n, d)
    
    # Print solution
    print_solution(path)


if __name__ == "__main__":
    main()
