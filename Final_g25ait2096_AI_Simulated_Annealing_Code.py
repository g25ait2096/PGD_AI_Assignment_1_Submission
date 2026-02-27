import random
import math
import time

# -------------------------------------------------
# Read input from file
# -------------------------------------------------
file_path = r"D:\Sanjay Marathe_Personal Data\IIT Jodhpur\Subject\AI\Assignment\Assignment_1\Solution\Code\Search Strategies\G25AIT2096_Q1_2_A_C_Memory_Bounded & Local Search\input.txt"

with open(file_path, "r") as f:
    lines = [line.strip() for line in f.readlines() if line.strip()]

# parse input state string or tuple format

def parse_state(s):
    return ''.join(c for c in s if c.isalnum() or c == 'B')

START = parse_state(lines[0])
GOAL  = parse_state(lines[1]) if len(lines) > 1 else "12345678B"

# goal positions for Manhattan distance
goal_pos = {c:(i//3, i%3) for i,c in enumerate(GOAL)}

# -------------------------------------------------
# Energy Function (Heuristic)
# -------------------------------------------------
def energy(state):
    dist = 0
    for i, ch in enumerate(state):
        if ch != 'B':
            r, c = i//3, i%3
            gr, gc = goal_pos[ch]
            dist += abs(r-gr) + abs(c-gc)
    return dist

# -------------------------------------------------
# Generate neighbors
# -------------------------------------------------
def neighbors(state):
    idx = state.index('B')
    r, c = idx//3, idx%3
    moves = []
    directions = [(-1,0),(1,0),(0,-1),(0,1)]

    for dr, dc in directions:
        nr, nc = r+dr, c+dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            nidx = nr*3 + nc
            s = list(state)
            s[idx], s[nidx] = s[nidx], s[idx]
            moves.append("".join(s))
    return moves

# -------------------------------------------------
# Simulated Annealing
# -------------------------------------------------
def simulated_annealing(start,
                        goal,
                        T=1000,
                        cooling_rate=0.995,
                        Tmin=0.001,
                        max_steps=100000):

    current = start
    current_E = energy(current)

    path = [current]
    visited = set([current])
    explored = 0

    start_time = time.time()

    while T > Tmin and explored < max_steps:
        if current == goal:
            break

        next_state = random.choice(neighbors(current))
        next_E = energy(next_state)

        dE = next_E - current_E

        # Accept better state
        if dE < 0:
            accept = True
        else:
            prob = math.exp(-dE / T)
            accept = random.random() < prob

        if accept:
            current = next_state
            current_E = next_E
            path.append(current)
            visited.add(current)

        T *= cooling_rate
        explored += 1

    end_time = time.time()

    return {
        "success": current == goal,
        "start_state": start,
        "goal_state": goal,
        "final_state": current,
        "path": path,
        "visited": list(visited),
        "moves": len(path)-1,
        "states_explored": explored,
        "time": end_time-start_time
    }

# -------------------------------------------------
# Run Solver
# -------------------------------------------------
result = simulated_annealing(START, GOAL)

print("\nVisited States:")
for v in result["visited"]:
    print(v)


for step in result["path"]:
    print(step[:3])
    print(step[3:6])
    print(step[6:])
    print("-----")
print()
print("Summary of Simulated Annealing Code Run")
print("Start State:", result["start_state"])
print("Goal State:", result["goal_state"])
print("Success:", result["success"])
print("Final State:", result["final_state"])
print("Moves:", result["moves"])
print("States Explored:", result["states_explored"])
print("Time:", round(result["time"],5),"seconds")