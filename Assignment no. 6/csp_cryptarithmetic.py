"""
Constraint Satisfaction Algorithm - Cryptarithmetic Problem
Solve cryptarithmetic puzzles using Backtracking with Constraint Satisfaction
Example: SEND + MORE = MONEY
"""

from itertools import permutations
import time

class CryptarithmeticCSP:
    """Solve cryptarithmetic problems using CSP"""
    
    def __init__(self, equation_str):
        """
        equation_str: string like "SEND + MORE = MONEY"
        """
        self.equation_str = equation_str
        self.operands, self.result = self.parse_equation(equation_str)
        self.all_chars = set()
        for operand in self.operands:
            self.all_chars.update(operand)
        self.all_chars.update(self.result)
        self.all_chars = list(self.all_chars)
        self.solution = None
        
    def parse_equation(self, equation_str):
        """Parse cryptarithmetic equation"""
        # Format: "SEND + MORE = MONEY"
        parts = equation_str.replace(' ', '').split('=')
        result = parts[1]
        operands = parts[0].split('+')
        return operands, result
    
    def is_valid(self, mapping):
        """Check if mapping satisfies constraints"""
        # Check that leading characters are not 0
        for operand in self.operands:
            if mapping.get(operand[0]) == 0:
                return False
        if mapping.get(self.result[0]) == 0:
            return False
        
        # Check arithmetic constraint
        operand_values = []
        for operand in self.operands:
            value = 0
            for char in operand:
                if char not in mapping:
                    return False
                value = value * 10 + mapping[char]
            operand_values.append(value)
        
        result_value = 0
        for char in self.result:
            if char not in mapping:
                return False
            result_value = result_value * 10 + mapping[char]
        
        return sum(operand_values) == result_value
    
    def solve_backtracking(self):
        """Solve using backtracking with constraint satisfaction"""
        start_time = time.time()
        
        print("="*60)
        print("CRYPTARITHMETIC PROBLEM - CONSTRAINT SATISFACTION")
        print("="*60)
        print(f"Equation: {self.equation_str}")
        print(f"Variables: {self.all_chars}")
        print(f"Domain: [0-9]\n")
        
        # Use permutations approach for small problems
        solutions = []
        
        # Get all digits [0-9]
        digits = list(range(10))
        
        # Find all permutations of digits that match our character count
        if len(self.all_chars) <= 10:
            for perm in permutations(digits, len(self.all_chars)):
                mapping = dict(zip(self.all_chars, perm))
                if self.is_valid(mapping):
                    solutions.append(mapping)
        
        end_time = time.time()
        
        if solutions:
            print(f"✓ FOUND {len(solutions)} SOLUTION(S)!\n")
            for i, solution in enumerate(solutions, 1):
                print(f"Solution {i}:")
                self.print_solution(solution)
                print()
        else:
            print("✗ No solution found!")
        
        print(f"Time Elapsed: {end_time - start_time:.4f} seconds")
        print("="*60)
        
        return solutions
    
    def print_solution(self, mapping):
        """Print solution in readable format"""
        operand_values = []
        for operand in self.operands:
            value = 0
            for char in operand:
                value = value * 10 + mapping[char]
            operand_values.append((operand, value))
        
        result_value = 0
        for char in self.result:
            result_value = result_value * 10 + mapping[char]
        
        # Print mapping
        print(f"Mapping: {', '.join(f'{char}={mapping[char]}' for char in sorted(self.all_chars))}")
        
        # Print equation with values
        equation_str = ' + '.join(f"{operand}({value})" for operand, value in operand_values)
        print(f"Equation: {equation_str} = {self.result}({result_value})")
        
        # Verify
        if sum(val for _, val in operand_values) == result_value:
            print("✓ Valid solution!")


def main():
    """Test cryptarithmetic solver"""
    
    print("\n--- Test Case 1: SEND + MORE = MONEY ---\n")
    crypto1 = CryptarithmeticCSP("SEND + MORE = MONEY")
    crypto1.solve_backtracking()
    
    print("\n--- Test Case 2: CROSS + ROADS = DANGER ---\n")
    crypto2 = CryptarithmeticCSP("CROSS + ROADS = DANGER")
    crypto2.solve_backtracking()
    
    print("\n--- Test Case 3: MATTER + MATTERS = PERFECT ---\n")
    crypto3 = CryptarithmeticCSP("MATTER + MATTERS = PERFECT")
    crypto3.solve_backtracking()


if __name__ == "__main__":
    main()
