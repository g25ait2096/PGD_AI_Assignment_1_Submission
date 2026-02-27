#Adversarial Search Extension (Minimax Formulation)
import time
import re

# =========================================================
# FILE INPUT
# =========================================================
FILE_PATH = r"D:\Sanjay Marathe_Personal Data\IIT Jodhpur\Subject\AI\Assignment\Assignment_1\Solution\Code\Search Strategies\G25AIT2096_Q1_2_D_Adversarial Search Extension\input.txt"

def read_input():
    with open(FILE_PATH, "r") as f:
        data = f.read().strip()
    return parse_input(data)

# =========================================================
# GAME STATE DEFINITIONS
# =========================================================

# Goal State
GOAL = ('1','2','3','4','5','6','7','8','B')

# Convert file/string input → tuple state
def parse_input(s):
    # Accept inputs like: ('1','2','3','B','4','6','7','5','8') or 123B46758 or 1 2 3 B 4 6 7 5 8
    s = s.strip()
    if not s:
        return tuple()

    # Try to split on common separators (commas, whitespace, parentheses)
    parts = [p.strip().strip("'\"") for p in re.split(r"[\s,()]+", s) if p.strip()]
    # If the entire state was provided as one token like 123B46758, split into characters
    if len(parts) == 1 and len(parts[0]) == 9:
        return tuple(parts[0])

    return tuple(parts)

# =========================================================
# HEURISTIC FUNCTION
# =========================================================
def manhattan(state):
    distance = 0
    for i, tile in enumerate(state):
        if tile == 'B':
            continue
        goal_index = GOAL.index(tile)
        x1, y1 = divmod(i,3)
        x2, y2 = divmod(goal_index,3)
        distance += abs(x1-x2) + abs(y1-y2)
    return distance

# =========================================================
# TERMINAL TEST
# =========================================================
def is_terminal(state, depth):
    return state == GOAL or depth == 0

# =========================================================
# UTILITY FUNCTION
# MAX tries to maximize score
# MIN tries to minimize score
# =========================================================
def utility(state, maximizing):
    if state == GOAL:
        return 100
    score = manhattan(state)
    return -score if maximizing else score

# =========================================================
# SUCCESSOR FUNCTION
# =========================================================
def get_neighbors(state):
    neighbors = []
    idx = state.index('B')
    x,y = divmod(idx,3)

    moves = {
        "UP": (-1,0),
        "DOWN": (1,0),
        "LEFT": (0,-1),
        "RIGHT": (0,1)
    }

    for move,(dx,dy) in moves.items():
        nx,ny = x+dx,y+dy
        if 0<=nx<3 and 0<=ny<3:
            new_idx = nx*3+ny
            new_state = list(state)
            new_state[idx],new_state[new_idx] = new_state[new_idx],new_state[idx]
            neighbors.append((tuple(new_state),move))
    return neighbors

# =========================================================
# MINIMAX SEARCH
# =========================================================
states_explored = 0
visited_states = []

def minimax(state, depth, maximizing):
    global states_explored, visited_states
    states_explored += 1
    visited_states.append(state)

    if is_terminal(state, depth):
        return utility(state, maximizing), []

    neighbors = get_neighbors(state)

    if maximizing:
        best_val = float('-inf')
        best_path = []

        for child,move in neighbors:
            val, path = minimax(child, depth-1, False)
            if val > best_val:
                best_val = val
                best_path = [move] + path

        return best_val, best_path

    else:
        best_val = float('inf')
        best_path = []

        for child,move in neighbors:
            val, path = minimax(child, depth-1, True)
            if val < best_val:
                best_val = val
                best_path = [move] + path

        return best_val, best_path


# =========================================================
# RUN PROGRAM
# =========================================================

start_state = read_input()

start_time = time.time()
score, path = minimax(start_state, depth=6, maximizing=True)
end_time = time.time()

# =========================================================
# OUTPUT
# =========================================================
print("\n========= OUTPUT =========")
print("Start State :", start_state)
print("Goal State  :", GOAL)

if start_state == GOAL:
    print("Status : Already Goal")
elif path:
    print("Status : Goal direction found (depth-limited)")
else:
    print("Status : No solution within depth")

print("\nHeuristic Used      : Manhattan Distance")
print("Depth Limit Used    : 6")
print("Path Returned       :", path)
print("Moves Count         :", len(path))
print("States Explored     :", states_explored)
print("Execution Time      :", round(end_time-start_time,4),"seconds")

print("\nVisited States:")
for s in visited_states:
    print(s)