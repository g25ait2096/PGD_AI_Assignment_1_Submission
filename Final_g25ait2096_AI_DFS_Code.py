# Depth-First Search (DFS): Explore deep into the library's "stacks".
from collections import deque
import time
import os

# =====================================================
# READ INPUT FROM FILE
# =====================================================

file_path = r"D:\Sanjay Marathe_Personal Data\IIT Jodhpur\Subject\AI\Assignment\Assignment_1\Solution\Code\Search Strategies\G25AIT2096_Q1_2_A_Uninformed_BFS_DFS\input.txt"

with open(file_path, "r") as f:
    start_str = f.read().strip()

# =====================================================
# PARSE INPUT
# =====================================================

# Remove parentheses, quotes, and split properly
cleaned = start_str.replace("(", "").replace(")", "").replace("'", "").replace(",", " ")
start = tuple(cleaned.split())
goal = tuple("12345678B")

dirs = {"Up": -3, "Down": 3, "Left": -1, "Right": 1}

# =====================================================
# VALID MOVES
# =====================================================

def valid_moves(state):
    i = state.index("B")
    r, c = divmod(i, 3)
    moves = []

    if r > 0:
        moves.append("Up")
    if r < 2:
        moves.append("Down")
    if c > 0:
        moves.append("Left")
    if c < 2:
        moves.append("Right")

    return moves

# =====================================================
# APPLY MOVE
# =====================================================

def apply(state, move):
    i = state.index("B")
    j = i + dirs[move]
    s = list(state)
    s[i], s[j] = s[j], s[i]
    return tuple(s)

# =====================================================
# DEPTH-FIRST SEARCH
# =====================================================

def dfs(start, goal):
    stack = [(start, [])]
    visited = set()
    explored = 0
    t0 = time.time()

    while stack:
        state, path = stack.pop()

        if state in visited:
            continue

        visited.add(state)
        explored += 1

        if state == goal:
            return True, start, path, explored, time.time() - t0

        for m in reversed(valid_moves(state)):
            nxt = apply(state, m)
            if nxt not in visited:
                stack.append((nxt, path + [m]))

    return False, start, [], explored, time.time() - t0

# =====================================================
# RUN DFS
# =====================================================

success, start_state, path, explored, t = dfs(start, goal)

print("Start State:", start_state)
print("Goal State :", goal)
print("Success    :", success)
print("Moves      :", len(path))
print("Path       :", path)
print("States Explored:", explored)
print("Time Taken :", t, "seconds")