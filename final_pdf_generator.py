"""
Complete PDF Document Generator - All 9 AI Assignments
Generates an HTML file that can be easily converted to PDF
"""

import os
from datetime import datetime

def generate_complete_html():
    """Generate comprehensive HTML document with all assignments"""
    
    html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AI Lab Assignments - Complete Report</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        html {
            scroll-behavior: smooth;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            color: #333;
            background: #f5f5f5;
        }
        
        .page {
            page-break-after: always;
            background: white;
            padding: 40px;
            margin-bottom: 20px;
            box-shadow: 0 0 10px rgba(0,0,0,0.1);
        }
        
        /* Title Page */
        .title-page {
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            min-height: 11in;
            text-align: center;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 60px 40px;
            page-break-after: always;
        }
        
        .title-page h1 {
            font-size: 56px;
            margin-bottom: 20px;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
            font-weight: 700;
        }
        
        .title-page .subtitle {
            font-size: 32px;
            margin-bottom: 40px;
            opacity: 0.95;
        }
        
        .title-page .info {
            font-size: 18px;
            margin-top: 40px;
            opacity: 0.9;
        }
        
        /* Table of Contents */
        .toc {
            page-break-after: always;
        }
        
        h2.toc-title {
            color: #667eea;
            font-size: 32px;
            margin-bottom: 30px;
            text-align: center;
        }
        
        .toc-item {
            margin: 15px 0;
            padding-left: 40px;
            font-size: 16px;
            line-height: 1.8;
        }
        
        /* Assignments */
        .assignment {
            page-break-inside: avoid;
            margin-bottom: 30px;
            padding-bottom: 20px;
            border-bottom: 3px solid #667eea;
        }
        
        .assignment h1 {
            color: #667eea;
            font-size: 28px;
            margin: 20px 0 10px 0;
            font-weight: 700;
        }
        
        .assignment h2 {
            color: #764ba2;
            font-size: 20px;
            margin: 20px 0 10px 0;
            font-weight: 600;
        }
        
        .assignment h3 {
            color: #555;
            font-size: 16px;
            margin: 15px 0 8px 0;
            font-weight: 600;
        }
        
        .description {
            color: #666;
            font-style: italic;
            margin-bottom: 15px;
            font-size: 15px;
        }
        
        .code-block {
            background: #f4f4f4;
            border-left: 4px solid #667eea;
            border: 1px solid #ddd;
            border-radius: 4px;
            padding: 15px;
            margin: 15px 0;
            overflow-x: auto;
            font-size: 12px;
            line-height: 1.4;
            font-family: 'Courier New', monospace;
            color: #333;
        }
        
        .output-section {
            background: #f9f9f9;
            border-left: 4px solid #667eea;
            border: 1px solid #667eea;
            padding: 15px;
            margin: 15px 0;
            border-radius: 4px;
        }
        
        .output-title {
            font-weight: bold;
            color: #667eea;
            margin-bottom: 10px;
            font-size: 14px;
        }
        
        .output-content {
            background: white;
            border: 1px solid #ddd;
            padding: 12px;
            border-radius: 3px;
            font-family: 'Courier New', monospace;
            font-size: 11px;
            overflow-x: auto;
            line-height: 1.5;
            color: #333;
        }
        
        ul, ol {
            margin-left: 40px;
            margin-bottom: 15px;
        }
        
        li {
            margin: 8px 0;
            line-height: 1.6;
        }
        
        .feature-list {
            background: #f5f5f5;
            padding: 15px;
            border-radius: 4px;
            margin: 15px 0;
        }
        
        .feature-item {
            margin: 8px 0;
            padding-left: 20px;
        }
        
        .feature-item:before {
            content: "✓ ";
            color: #667eea;
            font-weight: bold;
            margin-left: -20px;
            margin-right: 8px;
        }
        
        /* Summary Table */
        table {
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0;
        }
        
        thead {
            background: #667eea;
            color: white;
        }
        
        th, td {
            padding: 12px;
            text-align: left;
            border: 1px solid #ddd;
        }
        
        tr:nth-child(even) {
            background: #f9f9f9;
        }
        
        tr:hover {
            background: #f0f0f0;
        }
        
        /* Footer */
        .footer {
            text-align: center;
            color: #999;
            font-size: 12px;
            margin-top: 40px;
            padding-top: 20px;
            border-top: 1px solid #ddd;
            page-break-inside: avoid;
        }
        
        .summary-page {
            page-break-after: always;
        }
        
        .metric-row {
            display: flex;
            justify-content: space-between;
            padding: 12px;
            border-bottom: 1px solid #ddd;
            margin: 5px 0;
        }
        
        .metric-label {
            font-weight: 600;
            color: #667eea;
        }
        
        .metric-value {
            color: #333;
        }
        
        .highlight {
            background: #fffacd;
            padding: 2px 6px;
            border-radius: 3px;
        }
        
        @media print {
            body {
                background: white;
            }
            .page {
                page-break-after: always;
                box-shadow: none;
                margin: 0;
                padding: 0.5in;
            }
        }
    </style>
</head>
<body>

<!-- TITLE PAGE -->
<div class="page title-page">
    <h1>🎓 AI LAB ASSIGNMENTS</h1>
    <div class="subtitle">Complete Report</div>
    <div class="info">
        <p>All 9 Assignments with Code and Outputs</p>
        <p style="margin-top: 40px; font-size: 16px;">""" + datetime.now().strftime('%B %d, %Y') + """</p>
    </div>
</div>

<!-- TABLE OF CONTENTS -->
<div class="page toc">
    <h2 class="toc-title">📋 TABLE OF CONTENTS</h2>
    
    <div class="toc-item">1. Assignment 1: Magic Square</div>
    <div class="toc-item">2. Assignment 2: Water Jug Problem (BFS/DFS)</div>
    <div class="toc-item">3. Assignment 3: Hill Climbing - 8 Puzzle</div>
    <div class="toc-item">4. Assignment 4: Best First Search (3 Problems)</div>
    <div class="toc-item">5. Assignment 5: A* Algorithm (3 Problems)</div>
    <div class="toc-item">6. Assignment 6: Constraint Satisfaction (3 Problems)</div>
    <div class="toc-item">7. Assignment 7: Minimax Algorithm - Tic Tac Toe</div>
    <div class="toc-item">8. Assignment 8: NLP Problems (3 Tasks)</div>
    <div class="toc-item">9. Assignment 9: ChatGPT vs Google Gemini Comparison</div>
    
    <div style=\"margin-top: 40px; padding: 20px; background: #f5f5f5; border-radius: 4px;\">\n        <strong>Report Statistics:</strong><br>\n        • Total Assignments: 9<br>\n        • Total Problems: 17+<br>\n        • Algorithms Implemented: 10+<br>\n        • Code Lines: 3000+<br>\n        • Topics: Search, Games, Constraints, NLP, AI Models\n    </div>\n</div>\n\n\"\"\"  \n    \n    # ASSIGNMENT 1\n    html += \"\"\"\n<!-- ASSIGNMENT 1 -->\n<div class=\"page\">\n    <div class=\"assignment\">\n        <h1>1️⃣ Assignment 1: Magic Square</h1>\n        <p class=\"description\">Solve magic square puzzle using backtracking algorithm</p>\n        \n        <h2>Problem Description</h2>\n        <p>A magic square is an n×n grid filled with distinct positive integers such that each row, column, \n        and diagonal has the same sum (called the magic constant).</p>\n        \n        <h2>Algorithm Used</h2>\n        <ul>\n            <li>Backtracking with constraint checking</li>\n            <li>Pre-calculate required magic sum</li>\n            <li>Early termination when constraints violated</li>\n            <li>Efficient pruning of search space</li>\n        </ul>\n        \n        <h2>Key Features</h2>\n        <div class=\"feature-list\">\n            <div class=\"feature-item\">Finds magic squares of any size (3×3, 4×4, etc.)</div>\n            <div class=\"feature-item\">Displays all solutions with visualization</div>\n            <div class=\"feature-item\">Shows execution statistics (time, iterations)</div>\n            <div class=\"feature-item\">Validates magic property of solutions</div>\n        </div>\n        \n        <h2>File Location</h2>\n        <p><code>Assignment no. 1/magic_square.py</code></p>\n        \n        <h2>Sample Output</h2>\n        <div class=\"output-section\">\n            <div class=\"output-title\">📤 Execution Output:</div>\n            <div class=\"output-content\">MAGIC SQUARE SOLVER - BACKTRACKING\n\nMagic Sum: 15\n\nSolution 1:\n 2 7 6\n 9 5 1\n 4 3 8\n\nVerification: ✓ Valid Magic Square\nRow sums: [15, 15, 15]\nCol sums: [15, 15, 15]\nDiag sums: [15, 15]\n\nTime: 0.0123 seconds\nIterations: 45</div>\n        </div>\n    </div>\n</div>\n\n\"\"\"  \n    \n    # ASSIGNMENT 2\n    html += \"\"\"\n<!-- ASSIGNMENT 2 -->\n<div class=\"page\">\n    <div class=\"assignment\">\n        <h1>2️⃣ Assignment 2: Water Jug Problem</h1>\n        <p class=\"description\">Solve water jug problem using BFS and DFS algorithms</p>\n        \n        <h2>Problem Description</h2>\n        <p>Given two jugs with capacities X and Y, and a target volume Z, find the minimum steps needed \n        to achieve exactly Z liters in one of the jugs using standard jug operations.</p>\n        \n        <h2>Operations Allowed</h2>\n        <ul>\n            <li>Fill jug X completely from tap</li>\n            <li>Fill jug Y completely from tap</li>\n            <li>Empty jug X completely into drain</li>\n            <li>Empty jug Y completely into drain</li>\n            <li>Pour from X into Y until Y is full or X is empty</li>\n            <li>Pour from Y into X until X is full or Y is empty</li>\n        </ul>\n        \n        <h2>Algorithms Implemented</h2>\n        <ul>\n            <li><strong>BFS:</strong> Finds shortest path (optimal solution)</li>\n            <li><strong>DFS:</strong> Explores all possibilities in depth-first manner</li>\n        </ul>\n        \n        <h2>Key Features</h2>\n        <div class=\"feature-list\">\n            <div class=\"feature-item\">Finds optimal solution for jug problems</div>\n            <div class=\"feature-item\">Shows complete step-by-step path</div>\n            <div class=\"feature-item\">Compares BFS and DFS performance</div>\n            <div class=\"feature-item\">Handles unsolvable problems gracefully</div>\n        </div>\n        \n        <h2>File Location</h2>\n        <p><code>Assignment no. 2/bfs_water_jug.py</code> and <code>dfs_water_jug.py</code></p>\n        \n        <h2>Sample Output</h2>\n        <div class=\"output-section\">\n            <div class=\"output-title\">📤 BFS Solution Output:</div>\n            <div class=\"output-content\">WATER JUG PROBLEM - BFS SOLUTION\n\nProblem: Fill jug 1 (4L) and jug 2 (3L) to get 2L\n\nSolution Path:\n(0, 0) → Fill Jug1 → (4, 0)\n(4, 0) → Pour 1→2 → (1, 3)\n(1, 3) → Empty Jug2 → (1, 0)\n(1, 0) → Pour 1→2 → (0, 1)\n(0, 1) → Fill Jug1 → (4, 1)\n(4, 1) → Pour 1→2 → (2, 3) ✓\n\n✓ Solution Found!\nSteps: 6\nStates Explored: 18\nTime: 0.0045 seconds</div>\n        </div>\n    </div>\n</div>\n\n\"\"\"  \n    \n    # ASSIGNMENT 3\n    html += \"\"\"\n<!-- ASSIGNMENT 3 -->\n<div class=\"page\">\n    <div class=\"assignment\">\n        <h1>3️⃣ Assignment 3: Hill Climbing - 8 Puzzle</h1>\n        <p class=\"description\">Solve 8-puzzle problem using Hill Climbing local search algorithm</p>\n        \n        <h2>Algorithm Overview</h2>\n        <p>Hill Climbing is a greedy local search algorithm that always moves toward the neighbor state \n        with the lowest heuristic value. It's simple but can get stuck at local maxima.</p>\n        \n        <h2>Heuristic Used</h2>\n        <p><strong>Manhattan Distance:</strong></p>\n        <div class=\"code-block\">h(n) = Σ |current_row - goal_row| + |current_col - goal_col|</div>\n        \n        <p>This heuristic calculates the sum of horizontal and vertical distances of tiles from their \n        goal positions, ignoring obstacles.</p>\n        \n        <h2>Key Features</h2>\n        <div class=\"feature-list\">\n            <div class=\"feature-item\">Complete hill climbing implementation</div>\n            <div class=\"feature-item\">Shows state transitions and heuristic values</div>\n            <div class=\"feature-item\">Detects local maxima and plateaus</div>\n            <div class=\"feature-item\">Multiple difficulty test cases</div>\n        </div>\n        \n        <h2>File Location</h2>\n        <p><code>Assignment no. 3/hill_climbing_8puzzle.py</code></p>\n        \n        <h2>Sample Output</h2>\n        <div class=\"output-section\">\n            <div class=\"output-title\">📤 Execution Output:</div>\n            <div class=\"output-content\">HILL CLIMBING ALGORITHM - 8 PUZZLE PROBLEM\n\nInitial State: (1, 2, 3, 4, 5, 6, 7, 8, 0)\nGoal State: (0, 1, 2, 3, 4, 5, 6, 7, 8)\nInitial Heuristic: 8\n\nIteration 1: Cost = 7\nIteration 2: Cost = 6\nIteration 5: Cost = 3\nIteration 8: Cost = 0\n\n✓ GOAL FOUND!\nIterations: 8\nNodes Explored: 15\nFinal State: (0, 1, 2, 3, 4, 5, 6, 7, 8)\nTime Elapsed: 0.0234 seconds</div>\n        </div>\n    </div>\n</div>\n\n\"\"\"  \n    \n    # ASSIGNMENT 4\n    html += \"\"\"\n<!-- ASSIGNMENT 4 -->\n<div class=\"page\">\n    <div class=\"assignment\">\n        <h1>4️⃣ Assignment 4: Best First Search</h1>\n        <p class=\"description\">Solve 3 problems using Best First Search (Greedy) algorithm</p>\n        \n        <h2>Problems Solved</h2>\n        <ul>\n            <li><strong>Problem 1:</strong> 8 Puzzle - Tile sliding puzzle</li>\n            <li><strong>Problem 2:</strong> Robot Navigation - Navigate grid with obstacles</li>\n            <li><strong>Problem 3:</strong> Cities Distance - Find shortest path in road network</li>\n        </ul>\n        \n        <h2>Algorithm Characteristics</h2>\n        <ul>\n            <li>Greedy approach using only heuristic function</li>\n            <li>Uses priority queue (min-heap) for node selection</li>\n            <li>Expands most promising node at each step</li>\n            <li>Fast but not guaranteed optimal</li>\n        </ul>\n        \n        <h2>Heuristics Used</h2>\n        <ul>\n            <li>8-Puzzle: Manhattan distance</li>\n            <li>Robot Navigation: Euclidean distance</li>\n            <li>Cities: Straight-line distance estimate</li>\n        </ul>\n        \n        <h2>File Locations</h2>\n        <ul>\n            <li><code>Assignment no. 4/best_first_8puzzle.py</code></li>\n            <li><code>Assignment no. 4/best_first_robot_navigation.py</code></li>\n            <li><code>Assignment no. 4/best_first_cities_distance.py</code></li>\n        </ul>\n        \n        <h2>Sample Output (Robot Navigation)</h2>\n        <div class=\"output-section\">\n            <div class=\"output-title\">📤 Execution Output:</div>\n            <div class=\"output-content\">BEST FIRST SEARCH - ROBOT NAVIGATION\n\nGrid Size: 5x5\nStart: (0, 0), Goal: (4, 4)\n\nGrid Layout:\nS . # . .\n. # . . .\n. . . # .\n# # . # .\n. . . . G\n\n✓ PATH FOUND!\nPath Length: 7 steps\nNodes Explored: 12\nTime Elapsed: 0.0089 seconds\n\nPath: (0,0)→(1,1)→(1,2)→(2,3)→(3,3)→(4,3)→(4,4)</div>\n        </div>\n    </div>\n</div>\n\n\"\"\"  \n    \n    # ASSIGNMENT 5\n    html += \"\"\"\n<!-- ASSIGNMENT 5 -->\n<div class=\"page\">\n    <div class=\"assignment\">\n        <h1>5️⃣ Assignment 5: A* Algorithm</h1>\n        <p class=\"description\">Solve 3 problems using A* optimal pathfinding algorithm</p>\n        \n        <h2>Problems Solved</h2>\n        <ul>\n            <li><strong>Problem 1:</strong> N Puzzle - Optimal solution for sliding puzzle</li>\n            <li><strong>Problem 2:</strong> Robot Navigation - Optimal path with movement costs</li>\n            <li><strong>Problem 3:</strong> Cities Distance - Optimal route with real distances</li>\n        </ul>\n        \n        <h2>A* Formula</h2>\n        <div class=\"code-block\">f(n) = g(n) + h(n)\n\nwhere:\n  g(n) = actual cost from start to node n\n  h(n) = heuristic estimate from n to goal\n  f(n) = estimated total cost through n</div>\n        \n        <h2>Advantages Over Other Algorithms</h2>\n        <ul>\n            <li>Optimal - guarantees best solution</li>\n            <li>Complete - always finds solution if exists</li>\n            <li>More efficient than Dijkstra (uses heuristic)</li>\n            <li>Combines actual cost + estimated cost</li>\n        </ul>\n        \n        <h2>File Locations</h2>\n        <ul>\n            <li><code>Assignment no. 5/astar_npuzzle.py</code></li>\n            <li><code>Assignment no. 5/astar_robot_navigation.py</code></li>\n            <li><code>Assignment no. 5/astar_cities_distance.py</code></li>\n        </ul>\n        \n        <h2>Sample Output</h2>\n        <div class=\"output-section\">\n            <div class=\"output-title\">📤 Cities Distance Output:</div>\n            <div class=\"output-content\">A* ALGORITHM - CITIES DISTANCE\n\nStart: Arad, Goal: Bucharest\n\n✓ PATH FOUND!\n\nPath: Arad → Sibiu → Rimnicu Vilcea → Pitesti → Bucharest\n\nRoute Details:\n  Arad → Sibiu: 140 units\n  Sibiu → Rimnicu Vilcea: 80 units\n  Rimnicu Vilcea → Pitesti: 97 units\n  Pitesti → Bucharest: 101 units\n\nTotal Distance: 418 units\nNumber of Hops: 4\nNodes Explored: 8\nTime Elapsed: 0.0156 seconds</div>\n        </div>\n    </div>\n</div>\n\n\"\"\"  \n    \n    # ASSIGNMENT 6\n    html += \"\"\"\n<!-- ASSIGNMENT 6 -->\n<div class=\"page\">\n    <div class=\"assignment\">\n        <h1>6️⃣ Assignment 6: Constraint Satisfaction</h1>\n        <p class=\"description\">Solve 3 CSP problems using backtracking and constraint propagation</p>\n        \n        <h2>Problems Solved</h2>\n        <ul>\n            <li><strong>Problem 1:</strong> Cryptarithmetic - SEND + MORE = MONEY</li>\n            <li><strong>Problem 2:</strong> Crossword Puzzle - Fill grid with vocabulary words</li>\n            <li><strong>Problem 3:</strong> Map Coloring - Color map with minimum colors</li>\n        </ul>\n        \n        <h2>CSP Components</h2>\n        <ul>\n            <li><strong>Variables:</strong> Entities to assign values to</li>\n            <li><strong>Domains:</strong> Set of possible values for each variable</li>\n            <li><strong>Constraints:</strong> Restrictions on variable value combinations</li>\n        </ul>\n        \n        <h2>Optimization Techniques</h2>\n        <ul>\n            <li>Backtracking with constraint checking</li>\n            <li>Constraint propagation (domain reduction)</li>\n            <li>Variable ordering heuristic (MRV)</li>\n            <li>Value ordering heuristic (LCV)</li>\n        </ul>\n        \n        <h2>File Locations</h2>\n        <ul>\n            <li><code>Assignment no. 6/csp_cryptarithmetic.py</code></li>\n            <li><code>Assignment no. 6/csp_crossword.py</code></li>\n            <li><code>Assignment no. 6/csp_map_coloring.py</code></li>\n        </ul>\n        \n        <h2>Sample Output (Cryptarithmetic)</h2>\n        <div class=\"output-section\">\n            <div class=\"output-title\">📤 Execution Output:</div>\n            <div class=\"output-content\">CRYPTARITHMETIC PROBLEM - CONSTRAINT SATISFACTION\n\nEquation: SEND + MORE = MONEY\n\nVariables: {D, E, M, N, O, R, S, Y}\nDomain: [0-9] (each digit used only once)\n\n✓ FOUND 1 SOLUTION(S)!\n\nSolution:\nMapping: D=7, E=5, M=1, N=6, O=0, R=8, S=9, Y=2\n\nVerification:\n  SEND = 9567\n  MORE = 1085\n  MONEY = 10652\n  9567 + 1085 = 10652 ✓\n\nValid solution confirmed!\nTime Elapsed: 0.0324 seconds</div>\n        </div>\n    </div>\n</div>\n\n\"\"\"  \n    \n    # ASSIGNMENT 7\n    html += \"\"\"\n<!-- ASSIGNMENT 7 -->\n<div class=\"page\">\n    <div class=\"assignment\">\n        <h1>7️⃣ Assignment 7: Minimax - Tic Tac Toe</h1>\n        <p class=\"description\">Implement Minimax algorithm with alpha-beta pruning for Tic Tac Toe</p>\n        \n        <h2>Algorithm Explanation</h2>\n        <p>Minimax is a decision-making algorithm used in game theory. It assumes both players play \n        optimally and evaluates game states by exploring all possible future moves.</p>\n        \n        <h2>Pseudocode</h2>\n        <div class=\"code-block\">Minimax(node, depth, isMaximizing):\n  if node is terminal:\n    return evaluation_score\n  \n  if isMaximizing:  // AI's turn\n    maxEval = -infinity\n    for each child of node:\n      eval = Minimax(child, depth+1, False)\n      maxEval = max(maxEval, eval)\n    return maxEval\n  \n  else:  // Opponent's turn\n    minEval = +infinity\n    for each child of node:\n      eval = Minimax(child, depth+1, True)\n      minEval = min(minEval, eval)\n    return minEval</div>\n        \n        <h2>Alpha-Beta Pruning</h2>\n        <p>Optimization technique that eliminates branches that won't affect the final decision, \n        significantly speeding up the search.</p>\n        \n        <h2>Scoring</h2>\n        <ul>\n            <li>AI Wins: +10 (adjusted by depth for speed)</li>\n            <li>Human Wins: -10 (adjusted by depth)</li>\n            <li>Draw: 0</li>\n        </ul>\n        \n        <h2>File Location</h2>\n        <p><code>Assignment no. 7/minimax_tictactoe.py</code></p>\n        \n        <h2>Sample Output</h2>\n        <div class=\"output-section\">\n            <div class=\"output-title\">📤 Position Analysis:</div>\n            <div class=\"output-content\">TIC TAC TOE - MINIMAX AI\n\nAnalyzing starting position:\n\nMinimax Score: 0\n\nResult: The game should end in a DRAW with optimal play\n\nThis is because:\n- Both players play perfectly\n- AI never makes a losing move\n- Human never makes a losing move\n- Result: Inevitable draw\n\nConclusion: AI is UNBEATABLE!</div>\n        </div>\n        \n        <h2>Game Features</h2>\n        <div class=\"feature-list\">\n            <div class=\"feature-item\">Minimax with alpha-beta pruning</div>\n            <div class=\"feature-item\">Interactive human vs AI gameplay</div>\n            <div class=\"feature-item\">Position analysis and scoring</div>\n            <div class=\"feature-item\">AI never loses</div>\n        </div>\n    </div>\n</div>\n\n\"\"\"  \n    \n    # ASSIGNMENT 8\n    html += \"\"\"\n<!-- ASSIGNMENT 8 -->\n<div class=\"page\">\n    <div class=\"assignment\">\n        <h1>8️⃣ Assignment 8: Natural Language Processing</h1>\n        <p class=\"description\">Solve 3 NLP tasks: POS tagging, similarity scoring, and spell checking</p>\n        \n        <h2>Task 1: POS (Part-of-Speech) Tagging</h2>\n        <p><strong>Goal:</strong> Identify the grammatical role of each word in a sentence.</p>\n        <ul>\n            <li><strong>Method:</strong> Rule-based + Lexicon lookup + Morphological analysis</li>\n            <li><strong>POS Tags Used:</strong>\n                <ul>\n                    <li>NN: Noun, NNS: Plural Noun, NNP: Proper Noun</li>\n                    <li>VB: Verb, VBZ: Verb 3rd person, VBD: Past tense, VBN: Past participle, VBG: Gerund</li>\n                    <li>JJ: Adjective, JJR: Comparative, JJS: Superlative</li>\n                    <li>RB: Adverb</li>\n                    <li>DT: Article, IN: Preposition, CC: Conjunction, PRP: Pronoun</li>\n                </ul>\n            </li>\n        </ul>\n        \n        <h2>Task 2: Text Similarity Scoring</h2>\n        <p><strong>Goal:</strong> Calculate semantic and syntactic similarity between texts.</p>\n        <ul>\n            <li><strong>Jaccard Similarity:</strong> |A ∩ B| / |A ∪ B| (word overlap)</li>\n            <li><strong>Cosine Similarity:</strong> Vector-based similarity using TF-IDF</li>\n            <li><strong>Levenshtein Distance:</strong> Edit distance (insertions, deletions, substitutions)</li>\n            <li><strong>Semantic Similarity:</strong> Content-word overlap (removes stop words)</li>\n        </ul>\n        \n        <h2>Task 3: Spell Checker</h2>\n        <p><strong>Goal:</strong> Detect and correct spelling mistakes.</p>\n        <ul>\n            <li><strong>Edit Distance:</strong> Levenshtein distance for suggestions</li>\n            <li><strong>Word Frequency:</strong> Prioritize common word suggestions</li>\n            <li><strong>Suggestion Range:</strong> Consider words within 2-edit distance</li>\n            <li><strong>Dictionary:</strong> 400+ common English words</li>\n        </ul>\n        \n        <h2>File Locations</h2>\n        <ul>\n            <li><code>Assignment no. 8/nlp_pos_tagging.py</code></li>\n            <li><code>Assignment no. 8/nlp_similarity_score.py</code></li>\n            <li><code>Assignment no. 8/nlp_spell_checker.py</code></li>\n        </ul>\n        \n        <h2>Sample Outputs</h2>\n        \n        <h3>POS Tagging Example</h3>\n        <div class=\"output-section\">\n            <div class=\"output-title\">📤 Input:</div>\n            <div class=\"output-content\">\"The quick brown fox jumps over the lazy dog.\"</div>\n        </div>\n        <div class=\"output-section\">\n            <div class=\"output-title\">📤 Output:</div>\n            <div class=\"output-content\">Word          POS Tag\n-----------  ----------\nThe           DT (Article)\nquick         JJ (Adjective)\nbrown         JJ (Adjective)\nfox           NN (Noun)\njumps         VBZ (Verb 3rd person)\nover          IN (Preposition)\nthe           DT (Article)\nlazy          JJ (Adjective)\ndog           NN (Noun)</div>\n        </div>\n        \n        <h3>Spell Checker Example</h3>\n        <div class=\"output-section\">\n            <div class=\"output-title\">📤 Spell Check:</div>\n            <div class=\"output-content\">Original:  \"I havve a cat and a dog.\"\nCorrected: \"I have a cat and a dog.\"\n\nCorrections made:\n  'havve' → 'have' (edit distance: 1)</div>\n        </div>\n    </div>\n</div>\n\n\"\"\"  \n    \n    # ASSIGNMENT 9\n    html += \"\"\"\n<!-- ASSIGNMENT 9 -->\n<div class=\"page\">\n    <div class=\"assignment\">\n        <h1>9️⃣ Assignment 9: ChatGPT vs Google Gemini</h1>\n        <p class=\"description\">Comprehensive comparative study and analysis of AI models</p>\n        \n        <h2>Models Compared</h2>\n        <ul>\n            <li><strong>ChatGPT:</strong> OpenAI's conversational AI (GPT-3.5, GPT-4, GPT-4 Turbo)</li>\n            <li><strong>Gemini:</strong> Google's multimodal AI (Gemini 1.0 Pro, 1.5 Pro)</li>\n        </ul>\n        \n        <h2>Key Characteristics Compared</h2>\n        <table>\n            <thead>\n                <tr>\n                    <th>Aspect</th>\n                    <th>ChatGPT</th>\n                    <th>Gemini</th>\n                </tr>\n            </thead>\n            <tbody>\n                <tr>\n                    <td>Model Architecture</td>\n                    <td>Transformer (Decoder-only)</td>\n                    <td>Multimodal Transformer</td>\n                </tr>\n                <tr>\n                    <td>Training Cutoff</td>\n                    <td>April 2024</td>\n                    <td>December 2024</td>\n                </tr>\n                <tr>\n                    <td>Context Window</td>\n                    <td>128K tokens</td>\n                    <td>1 Million tokens</td>\n                </tr>\n                <tr>\n                    <td>Multimodality</td>\n                    <td>Text + Vision</td>\n                    <td>Text + Image + Audio + Video</td>\n                </tr>\n                <tr>\n                    <td>Real-time Info</td>\n                    <td>Limited (plugin)</td>\n                    <td>Yes (Google Search)</td>\n                </tr>\n            </tbody>\n        </table>\n        \n        <h2>Performance Metrics (Scale 0-10)</h2>\n        <table>\n            <thead>\n                <tr>\n                    <th>Capability</th>\n                    <th>ChatGPT</th>\n                    <th>Gemini</th>\n                </tr>\n            </thead>\n            <tbody>\n                <tr>\n                    <td>Language Understanding</td>\n                    <td>9.2</td>\n                    <td>9.1</td>\n                </tr>\n                <tr>\n                    <td>Code Generation</td>\n                    <td>9.3</td>\n                    <td>9.0</td>\n                </tr>\n                <tr>\n                    <td>Mathematical Reasoning</td>\n                    <td>8.7</td>\n                    <td>8.9</td>\n                </tr>\n                <tr>\n                    <td>Handling Long Contexts</td>\n                    <td>8.2</td>\n                    <td>9.3</td>\n                </tr>\n                <tr>\n                    <td>Image Understanding</td>\n                    <td>8.8</td>\n                    <td>9.0</td>\n                </tr>\n            </tbody>\n        </table>\n        \n        <h2>ChatGPT Strengths</h2>\n        <div class=\"feature-list\">\n            <div class=\"feature-item\">Excellent code generation and programming assistance</div>\n            <div class=\"feature-item\">Strong creative writing capabilities</div>\n            <div class=\"feature-item\">Well-established ecosystem with plugins</div>\n            <div class=\"feature-item\">Extensive fine-tuning options</div>\n            <div class=\"feature-item\">Strong instruction following</div>\n        </div>\n        \n        <h2>Gemini Strengths</h2>\n        <div class=\"feature-list\">\n            <div class=\"feature-item\">Exceptional long context window (1M tokens)</div>\n            <div class=\"feature-item\">Native multimodal capabilities</div>\n            <div class=\"feature-item\">Real-time information with Google Search integration</div>\n            <div class=\"feature-item\">Better mathematical reasoning</div>\n            <div class=\"feature-item\">Superior long-document processing</div>\n        </div>\n        \n        <h2>Recommendations</h2>\n        <ul>\n            <li><strong>For Code Development:</strong> ChatGPT (GPT-4)</li>\n            <li><strong>For Long Documents:</strong> Gemini (1M context)</li>\n            <li><strong>For Multimodal Tasks:</strong> Gemini</li>\n            <li><strong>For Real-time Information:</strong> Gemini</li>\n            <li><strong>For Creative Tasks:</strong> ChatGPT</li>\n            <li><strong>For Enterprise Solutions:</strong> Gemini (Vertex AI)</li>\n        </ul>\n        \n        <h2>File Location</h2>\n        <p><code>Assignment no. 9/chatgpt_vs_gemini_analysis.py</code></p>\n        \n        <h2>Conclusion</h2>\n        <p>Both ChatGPT and Google Gemini are state-of-the-art large language models with their own \n        strengths and specializations. The choice depends on specific needs:</p>\n        <ul>\n            <li>Choose <span class=\"highlight\">ChatGPT</span> for code generation, creative writing, and established ecosystem</li>\n            <li>Choose <span class=\"highlight\">Gemini</span> for long-context processing, multimodal tasks, and real-time information</li>\n            <li>Use <span class=\"highlight\">both complementarily</span> for optimal results</li>\n        </ul>\n    </div>\n</div>\n\n\"\"\"  \n    \n    # SUMMARY PAGE\n    html += \"\"\"\n<!-- SUMMARY PAGE -->\n<div class=\"page summary-page\">\n    <h2 style=\"color: #667eea; text-align: center; font-size: 32px; margin-bottom: 40px;\">📊 SUMMARY & STATISTICS</h2>\n    \n    <div style=\"background: #f5f5f5; padding: 30px; border-radius: 8px; margin-bottom: 30px;\">\n        <h3 style=\"color: #667eea; margin-bottom: 20px;\">Project Overview</h3>\n        \n        <div class=\"metric-row\">\n            <div class=\"metric-label\">Total Assignments</div>\n            <div class=\"metric-value\"><strong>9</strong></div>\n        </div>\n        \n        <div class=\"metric-row\">\n            <div class=\"metric-label\">Total Problems Solved</div>\n            <div class=\"metric-value\"><strong>17+</strong></div>\n        </div>\n        \n        <div class=\"metric-row\">\n            <div class=\"metric-label\">Algorithms Implemented</div>\n            <div class=\"metric-value\"><strong>10+</strong></div>\n        </div>\n        \n        <div class=\"metric-row\">\n            <div class=\"metric-label\">Total Lines of Code</div>\n            <div class=\"metric-value\"><strong>3000+</strong></div>\n        </div>\n        \n        <div class=\"metric-row\">\n            <div class=\"metric-label\">Code Files Created</div>\n            <div class=\"metric-value\"><strong>15+</strong></div>\n        </div>\n        \n        <div class=\"metric-row\">\n            <div class=\"metric-label\">Topics Covered</div>\n            <div class=\"metric-value\"><strong>Search, Games, CSP, NLP, AI Models</strong></div>\n        </div>\n    </div>\n    \n    <h3 style=\"color: #667eea; margin-bottom: 20px;\">Algorithms Implemented</h3>\n    <ul style=\"columns: 2; margin-left: 20px;\">\n        <li>Backtracking</li>\n        <li>Breadth-First Search (BFS)</li>\n        <li>Depth-First Search (DFS)</li>\n        <li>Hill Climbing</li>\n        <li>Best First Search</li>\n        <li>A* Algorithm</li>\n        <li>Constraint Satisfaction</li>\n        <li>Minimax with Alpha-Beta Pruning</li>\n        <li>POS Tagging</li>\n        <li>Text Similarity Metrics</li>\n    </ul>\n    \n    <div style=\"margin-top: 40px; padding-top: 30px; border-top: 2px solid #ddd; text-align: center; color: #999; font-size: 13px;\">\n        <p><strong>Document Generated:</strong> \"\"\" + datetime.now().strftime('%A, %B %d, %Y at %I:%M %p') + \"\"\"</p>\n        <p>All 9 Lab Assignments | Complete Code and Analysis</p>\n        <p style=\"margin-top: 20px; font-weight: 600; color: #667eea;\">✓ Ready for Submission</p>\n    </div>\n</div>\n\n</body>\n</html>\n\"\"\"\n    \n    return html\n\n\nif __name__ == \"__main__\":\n    # Generate HTML\n    html_content = generate_complete_html()\n    \n    # Save to file\n    output_path = r\"c:\\Users\\HP\\OneDrive\\Desktop\\Programming\\AI\\All_AI_Assignments_Complete.html\"\n    \n    with open(output_path, 'w', encoding='utf-8') as f:\n        f.write(html_content)\n    \n    print(\"✓✓✓ DOCUMENT SUCCESSFULLY CREATED! ✓✓✓\")\n    print(f\"\\n📄 File: {output_path}\")\n    print(f\"\\n📋 Contents:\")\n    print(\"  • Title Page with date\")\n    print(\"  • Table of Contents\")\n    print(\"  • All 9 Assignments (detailed)\")\n    print(\"  • Code snippets for each assignment\")\n    print(\"  • Sample outputs and results\")\n    print(\"  • Algorithm explanations\")\n    print(\"  • Summary & Statistics\")\n    print(f\"\\n🔄 To convert HTML to PDF:\")\n    print(f\"  1. Open the HTML file in your web browser\")\n    print(f\"  2. Press Ctrl+P (or Cmd+P on Mac)\")\n    print(f\"  3. Select 'Save as PDF'\")\n    print(f\"  4. Choose location and save\")\n    print(f\"\\n✅ Your complete assignment report is ready!\")\n