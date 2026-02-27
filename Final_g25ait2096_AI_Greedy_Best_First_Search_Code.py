#Greedy Best-First Search: Prioritize based on immediate appearance.
# =====================================================
# Greedy Best-First Search (8-Puzzle)
# Heuristic: Manhattan Distance
# =====================================================

import heapq
import time

# =====================================================
# 1. READ INPUT FROM FILE
# =====================================================
file_path = r"D:\Sanjay Marathe_Personal Data\IIT Jodhpur\Subject\AI\Assignment\Assignment_1\Solution\Code\Search Strategies\G25AIT2096_Q1_2_A_B_Informed_Search\input.txt"

with open(file_path, "r") as f:
    input_str = f.read().strip()

# Parse the tuple and convert to string
start_tuple = eval(input_str)
start = "".join(start_tuple)

goal = "12345678B"

# =====================================================
# 2. PRECOMPUTE GOAL POSITIONS
# =====================================================
goal_pos = {goal[i]: (i // 3, i % 3) for i in range(9)}

# =====================================================
# 3. HEURISTIC FUNCTION (Manhattan Distance)
# =====================================================
def heuristic(state):
    distance = 0
    for i, tile in enumerate(state):
        if tile == 'B':
            continue
        x, y = i // 3, i % 3
        gx, gy = goal_pos[tile]
        distance += abs(x - gx) + abs(y - gy)
    return distance

# =====================================================
# 4. GENERATE NEIGHBOR STATES
# =====================================================
def neighbors(state):
    idx = state.index('B')
    x, y = idx // 3, idx % 3

    moves = []
    directions = {
        "Up": (x - 1, y),
        "Down": (x + 1, y),
        "Left": (x, y - 1),
        "Right": (x, y + 1)
    }

    for move, (nx, ny) in directions.items():
        if 0 <= nx < 3 and 0 <= ny < 3:
            new_idx = nx * 3 + ny
            new_state = list(state)
            new_state[idx], new_state[new_idx] = new_state[new_idx], new_state[idx]
            moves.append(("".join(new_state), move))

    return moves

# =====================================================
# 5. GREEDY BEST-FIRST SEARCH
# =====================================================
def greedy_bfs(start, goal):
    start_time = time.time()

    priority_queue = []
    heapq.heappush(priority_queue, (heuristic(start), start, []))

    visited = set()
    visited_order = []

    states_explored = 0

    while priority_queue:
        h, current_state, path = heapq.heappop(priority_queue)

        if current_state in visited:
            continue

        visited.add(current_state)
        visited_order.append(current_state)
        states_explored += 1

        if current_state == goal:
            end_time = time.time()
            return {
                "success": True,
                "start_state": start,
                "goal_state": goal,
                "path": path,
                "moves": len(path),
                "states_explored": states_explored,
                "cost": len(path),
                "visited": visited_order,
                "time_taken": end_time - start_time
            }

        for next_state, move in neighbors(current_state):
            if next_state not in visited:
                heapq.heappush(priority_queue,
                               (heuristic(next_state),
                                next_state,
                                path + [move]))

    return {"success": False}

# =====================================================
# 6. RUN ALGORITHM
# =====================================================
result = greedy_bfs(start, goal)

# =====================================================
# 7. DISPLAY OUTPUT
# =====================================================
if result["success"]:
    print("\n=========== SUCCESS ===========\n")
    print("Start State :", result["start_state"])
    print("Goal State  :", result["goal_state"])
    print("Heuristic   : Manhattan Distance\n")

    print("Moves Required :", result["moves"])
    print("Path Taken     :", result["path"])
    print("Total States Explored :", result["states_explored"])
    print("Path Cost :", result["cost"])
    print("Visited States :", result["visited"])
    print("Time Taken :", result["time_taken"], "seconds")
else:
    print("FAILURE: No solution found")