# a.Iterative Deepening A* (IDA*): Use the same heuristics as A* but with depth-bound adjustments
import time

# =========================================================
# 1. READ INPUT FROM FILE
# =========================================================
file_path = r"D:\Sanjay Marathe_Personal Data\IIT Jodhpur\Subject\AI\Assignment\Assignment_1\Solution\Code\Search Strategies\G25AIT2096_Q1_2_A_C_Memory_Bounded & Local Search\input.txt"

with open(file_path, "r") as f:
    lines = [line.strip() for line in f.readlines() if line.strip()]

# Parse input - handle both plain string and tuple format
def parse_state(s):
    # Extract only alphanumeric characters and 'B'
    return ''.join(c for c in s if c.isalnum() or c == 'B')

START = parse_state(lines[0])
GOAL  = parse_state(lines[1]) if len(lines) > 1 else "12345678B"

# =========================================================
# 2. MOVES MAP
# =========================================================
MOVES = {
    0:[1,3], 1:[0,2,4], 2:[1,5],
    3:[0,4,6], 4:[1,3,5,7], 5:[2,4,8],
    6:[3,7], 7:[4,6,8], 8:[5,7]
}

# =========================================================
# 3. HEURISTICS
# =========================================================
def h1(state):
    return sum(1 for i in range(9) if state[i] != GOAL[i] and state[i] != 'B')

goal_pos = {GOAL[i]:i for i in range(9)}

def h2(state):
    dist = 0
    for i,ch in enumerate(state):
        if ch != 'B':
            gi = goal_pos[ch]
            dist += abs(i//3 - gi//3) + abs(i%3 - gi%3)
    return dist

def heuristic(state, mode):
    return h1(state) if mode==1 else h2(state)

# =========================================================
# 4. IDA* SEARCH
# =========================================================
def ida_star(start, mode):
    start_time = time.time()
    bound = heuristic(start, mode)
    path = [start]
    visited = []          # stores explored states
    states = 0

    def search(g, bound):
        nonlocal states
        node = path[-1]

        f = g + heuristic(node, mode)
        if f > bound:
            return f

        if node == GOAL:
            return "FOUND"

        min_bound = float('inf')
        states += 1
        visited.append(node)

        blank = node.index('B')

        for nxt in MOVES[blank]:
            new = list(node)
            new[blank], new[nxt] = new[nxt], new[blank]
            new = "".join(new)

            if new not in path:
                path.append(new)
                t = search(g+1, bound)

                if t == "FOUND":
                    return "FOUND"

                if t < min_bound:
                    min_bound = t

                path.pop()

        return min_bound

    while True:
        t = search(0, bound)
        if t == "FOUND":
            return path, visited, states, time.time()-start_time

        if t == float('inf'):
            return None, visited, states, time.time()-start_time

        bound = t

# =========================================================
# 5. RUN BOTH HEURISTICS
# =========================================================
for mode in [1,2]:
    print("\n===== Running IDA* with h{} =====".format(mode))

    path, visited, explored, t = ida_star(START, mode)

    print("Start State:", START)
    print("Goal State :", GOAL)

    if path:
        print("\nSuccess")
        print("Moves =", len(path)-1)
        print("States explored =", explored)
        print("Time =", round(t,4),"seconds")

        print("\nVisited States List:")
        print(visited)

        print("\nSolution Path:")
        for p in path:
            print(p[0:3])
            print(p[3:6])
            print(p[6:9])
            print("---")
    else:
        print("Failure")