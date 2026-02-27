#A system glitch has scrambled a 3x3 shelf of rare manuscripts.
#Program a robotic sorter to restore order using the BFS algorithms to organize the library:
import time
from collections import deque
import ast

# READ INPUT from Input File
path = r"D:\Sanjay Marathe_Personal Data\IIT Jodhpur\Subject\AI\Assignment\Assignment_1\Solution\Code\Search Strategies\input.txt"

with open(path, "r") as f:
    data = f.read().strip()

# Convert tuple string to actual tuple
start_state = ast.literal_eval(data)

goal_state = ('1','2','3','4','5','6','7','8','B')

# Neighbors

def get_neighbors(state):
    moves = []
    i = state.index('B')
    row, col = divmod(i,3)

    directions = {
        "Up": (-1,0),
        "Down": (1,0),
        "Left": (0,-1),
        "Right": (0,1)
    }

    for action,(dr,dc) in directions.items():
        r,c = row+dr, col+dc
        if 0<=r<3 and 0<=c<3:
            j = r*3+c
            lst = list(state)
            lst[i], lst[j] = lst[j], lst[i]
            moves.append((tuple(lst), action))

    return moves

def print_state(state):
    for i in range(0,9,3):
        print(" ".join(state[i:i+3]))
    print()

# BFS SEARCH

def bfs(start, goal):
    start_time = time.time()

    queue = deque([(start, [])])
    visited = set([start])
    not_visited = []

    states_explored = 0

    while queue:
        state, path = queue.popleft()
        states_explored += 1

        if state == goal:
            end_time = time.time()
            return {
                "success": True,
                "path": path,
                "moves": len(path),
                "cost": len(path),
                "explored": states_explored,
                "visited": visited,
                "not_visited": not_visited,
                "time": end_time-start_time
            }

        for neighbor, action in get_neighbors(state):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path+[action]))
                not_visited.append(neighbor)

    return {"success": False}

# RUN

result = bfs(start_state, goal_state)

# BFS OUTPUT REPORT
# =====================================================

print("\n===== BFS SEARCH REPORT =====\n")

print("Start State:")
print_state(start_state)

print("Goal State:")
print_state(goal_state)

print("Success:", result["success"])
print("Search Algorithm: BFS")
print("Heuristic Used: None (Uninformed Search)\n")

if result["success"]:
    print("Optimal Path:", result["path"])
    print("Minimum Moves:", result["moves"])
    print("Path Cost:", result["cost"])

print("\nTotal States Explored:", result["explored"])
print("Visited States:", len(result["visited"]))
print("Not Visited States Stored:", len(result["not_visited"]))
print("Execution Time:", round(result["time"],5),"seconds")

