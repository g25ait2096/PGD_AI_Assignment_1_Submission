#MinMax with Alpha–Beta Pruning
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
GOAL = ('1','2','3','4','5','6','7','8','B')

def parse_input(s):
    s = s.strip()
    if not s:
        return tuple()

    parts = [p.strip().strip("'\"") for p in re.split(r"[\s,()]+", s) if p.strip()]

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
# PLAIN MINIMAX
# =========================================================
minimax_states = 0
minimax_visited = []

def minimax(state, depth, maximizing):
    global minimax_states, minimax_visited
    minimax_states += 1
    minimax_visited.append(state)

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
# ALPHA-BETA PRUNING
# =========================================================
ab_states = 0
ab_visited = []

def alphabeta(state, depth, alpha, beta, maximizing):
    global ab_states, ab_visited
    ab_states += 1
    ab_visited.append(state)

    if is_terminal(state, depth):
        return utility(state, maximizing), []

    neighbors = get_neighbors(state)

    if maximizing:
        best_path = []
        value = float('-inf')

        for child,move in neighbors:
            score, path = alphabeta(child, depth-1, alpha, beta, False)

            if score > value:
                value = score
                best_path = [move] + path

            alpha = max(alpha, value)

            # PRUNING CONDITION
            if beta <= alpha:
                break

        return value, best_path

    else:
        best_path = []
        value = float('inf')

        for child,move in neighbors:
            score, path = alphabeta(child, depth-1, alpha, beta, True)

            if score < value:
                value = score
                best_path = [move] + path

            beta = min(beta, value)

            # PRUNING CONDITION
            if beta <= alpha:
                break

        return value, best_path


# =========================================================
# RUN BOTH ALGORITHMS
# =========================================================
start_state = read_input()

# ---------- MINIMAX ----------
t1 = time.time()
score1, path1 = minimax(start_state, 6, True)
t2 = time.time()

# ---------- ALPHA-BETA ----------
t3 = time.time()
score2, path2 = alphabeta(start_state, 6, float('-inf'), float('inf'), True)
t4 = time.time()

# =========================================================
# OUTPUT
# =========================================================
print("\n========== COMPARISON RESULT ==========")
print("Start State :", start_state)
print("Goal State  :", GOAL)

print("\n--- PLAIN MINIMAX ---")
print("Path :", path1)
print("Moves:", len(path1))
print("Visited States:", minimax_states)
print("Time:", round(t2-t1,5),"sec")

print("\n--- ALPHA-BETA PRUNING ---")
print("Path :", path2)
print("Moves:", len(path2))
print("Visited States:", ab_states)
print("Time:", round(t4-t3,5),"sec")

print("\n========== EFFICIENCY GAIN ==========")
print("States Saved:", minimax_states - ab_states)
print("Time Saved:", round((t2-t1)-(t4-t3),5),"sec")