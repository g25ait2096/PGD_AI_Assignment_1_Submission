import time

# =====================================================
# FILE PATH
# =====================================================
FILE_PATH = r"D:\Sanjay Marathe_Personal Data\IIT Jodhpur\Subject\AI\Assignment\Assignment_1\Solution\Code\AI_Constraint Satisfaction Problem\input.txt"

# =====================================================
# READ INPUT FILE
# =====================================================
def read_input(path):
    bots = []
    slots = []
    unary_constraints = {}
    binary_constraints = []

    with open(path, "r") as f:
        lines = [l.strip() for l in f if l.strip()]

    mode = None

    for line in lines:

        if line.startswith("BOTS"):
            bots = line.split("=")[1].strip().split(",")

        elif line.startswith("SLOTS"):
            slots = line.split("=")[1].strip().split(",")

        elif "UNARY_CONSTRAINTS" in line:
            mode = "unary"
            continue

        elif "BINARY_CONSTRAINTS" in line:
            mode = "binary"
            continue

        elif "GLOBAL_CONSTRAINT" in line:
            mode = "global"
            continue

        else:
            if mode == "unary":
                var, val = line.split("!=")
                unary_constraints[var.strip()] = val.strip()

            elif mode == "binary":
                a, b = line.split("!=")
                binary_constraints.append((a.strip(), b.strip()))

    return bots, slots, unary_constraints, binary_constraints


# =====================================================
# FORWARD CHECKING
# =====================================================
def draw_constraint_graph(slots, edges):
    print("\n================ CONSTRAINT GRAPH ================\n")
    graph = {s: [] for s in slots}
    for a, b in edges:
        if a in graph and b in graph:
            graph[a].append(b)
            graph[b].append(a)

    print("Adjacency List Representation:\n")
    for node in graph:
        print(f"{node} -> {graph[node]}")

    print("\nGraph Structure:\n")
    try:
        import matplotlib
        matplotlib.use('Agg')
        import matplotlib.pyplot as plt
        import networkx as nx

        G = nx.Graph()
        G.add_nodes_from(slots)
        valid_edges = [(a, b) for a, b in edges if a in slots and b in slots]
        G.add_edges_from(valid_edges)
        pos = None
        try:
            pos = nx.spring_layout(G)
        except Exception:
            pos = None
        plt.figure(figsize=(max(4, len(slots)), 4))
        if pos is None:
            nx.draw(G, with_labels=True, node_color='lightblue', node_size=1200, font_size=10)
        else:
            nx.draw(G, pos, with_labels=True, node_color='lightblue', node_size=1200, font_size=10)
        filename = "constraint_graph.png"
        plt.title('Constraint Graph (No Back-to-Back)')
        plt.savefig(filename, bbox_inches='tight')
        plt.close()
        print(f"Graphical constraint graph saved to {filename}")
        return filename
    except Exception:
        print("(Graphical draw not available. Showing ASCII/fallback view.)\n")
        if valid_edges := [(a, b) for a, b in edges if a in slots and b in slots]:
            for a, b in valid_edges:
                print(f"{a} -- {b}")
        else:
            print("No valid edges to display.")
    print("\n==================================================\n")
    return None


def forward_check(var, value, domains, neighbors):
    temp = {v:list(domains[v]) for v in domains}

    for n in neighbors[var]:
        if value in temp[n]:
            temp[n].remove(value)
            if not temp[n]:
                return None
    return temp


# =====================================================
# MRV HEURISTIC
# =====================================================
def select_mrv(domains, assignment):
    unassigned = [v for v in domains if v not in assignment]
    return min(unassigned, key=lambda v: len(domains[v]))


# =====================================================
# BACKTRACKING SEARCH
# =====================================================
def backtrack(assignment, domains, neighbors, bots, counter):

    if len(assignment) == len(domains):
        if set(assignment.values()) == set(bots):
            return assignment, counter
        return None, counter

    var = select_mrv(domains, assignment)

    for value in domains[var]:
        counter += 1

        # local consistency
        valid = True
        for n in neighbors[var]:
            if n in assignment and assignment[n] == value:
                valid = False
                break
        if not valid:
            continue

        new_domains = forward_check(var, value, domains, neighbors)
        if new_domains is None:
            continue

        assignment[var] = value
        result, counter = backtrack(assignment, new_domains, neighbors, bots, counter)
        if result:
            return result, counter
        del assignment[var]

    return None, counter


# =====================================================
# AC-3 ALGORITHM
# =====================================================
def ac3(domains, edges):
    queue = list(edges)

    while queue:
        xi, xj = queue.pop(0)
        if revise(domains, xi, xj):
            if not domains[xi]:
                return False
            for xk,_ in edges:
                if xk != xi:
                    queue.append((xk, xi))
    return True


def revise(domains, xi, xj):
    revised = False
    for x in domains[xi][:]:
        if not any(x != y for y in domains[xj]):
            domains[xi].remove(x)
            revised = True
    return revised


# =====================================================
# PERFORMANCE EVALUATION
# =====================================================
def evaluate_performance(count, total_time):
    if count <= 10 and total_time < 0.01:
        return "Excellent pruning efficiency"
    elif count <= 30:
        return "Moderate efficiency"
    else:
        return "Inefficient search"


# =====================================================
# MAIN
# =====================================================
def main():

    bots, slots, unary, binary = read_input(FILE_PATH)

    # initial domains
    domains = {s:list(bots) for s in slots}

    # apply unary constraints
    for var,val in unary.items():
        if val in domains[var]:
            domains[var].remove(val)

    # neighbors
    neighbors = {s:[] for s in slots}
    for a,b in binary:
        neighbors[a].append(b)
        neighbors[b].append(a)

    print("\n========== INPUT ==========")
    print("Slots :", slots)
    print("Bots  :", bots)

    # draw constraint graph before solving
    graph_file = draw_constraint_graph(slots, binary)
    if graph_file:
        try:
            import os
            os.startfile(graph_file)
        except Exception:
            pass

    # AC3 preprocessing
    ac3(domains, binary)

    start = time.time()
    solution, count = backtrack({}, domains, neighbors, bots, 0)
    end = time.time()

    total_time = round(end-start, 6)
    performance = evaluate_performance(count, total_time)

    # =====================================================
    # RESULT REPORT
    # =====================================================
    print("\n========== CSP RESULT ==========")

    print("Status              :", "SUCCESS" if solution else "FAILURE")
    print("Heuristic Used      : MRV (Minimum Remaining Values)")
    print("Inference Method    : Forward Checking + AC3")

    print("\nConstraints Applied:")
    print(" • Adjacent slots cannot have same bot")
    for k,v in unary.items():
        print(f" • {k} != {v}")
    print(" • All bots must appear at least once")

    if solution:
        print("\nFinal Assignment:")
        for k in sorted(solution):
            print(f" {k} = {solution[k]}")

    print("\nTotal Assignments Tried :", count)
    print("Total Time Taken (sec)  :", total_time)
    print("Performance Evaluation  :", performance)
    print("=================================")


if __name__ == "__main__":
    main()