import heapq
def run_search(graph, h, start, goal):
    # priority queue me (f, g, node, path) store karte hain
    pq = [(h[start], 0, start, [start])]
    best_g = {start: 0}
    popped_order = []
    expanded = []

    while pq:
        f, g, curr, path = heapq.heappop(pq)

        # purani / stale entry ho to skip kar do
        if g != best_g.get(curr, float("inf")):
            continue

        popped_order.append((curr, g, h[curr], f))

        # goal mil jaye to yahin ruk jate hain (goal ko expanded count me nahi gin rahe)
        if curr == goal:
            return {
                "path": path,
                "cost": g,
                "popped_order": popped_order,
                "expanded": expanded,
                "expanded_count": len(expanded),
            }

        expanded.append(curr)

        for nxt, weight in graph.get(curr, []):
            new_g = g + weight
            if new_g < best_g.get(nxt, float("inf")):
                best_g[nxt] = new_g
                new_f = new_g + h[nxt]
                heapq.heappush(pq, (new_f, new_g, nxt, path + [nxt]))

    return None


def audit_heuristic(graph, h, actual_rem):
    adm_ok = {}
    for node in h:
        adm_ok[node] = h[node] <= actual_rem[node]

    edge_checks = []
    for u, nbrs in graph.items():
        for v, cost in nbrs:
            lhs = h[u]
            rhs = cost + h[v]
            edge_checks.append((f"{u}->{v}", lhs, rhs, lhs <= rhs))

    return adm_ok, edge_checks


if __name__ == "__main__":
    graph = {
        "S": [("A", 1), ("B", 4)],
        "A": [("C", 2)],
        "B": [("G", 5)],
        "C": [("G", 3)],
        "G": [],
    }

    h_given = {"S": 5, "A": 4, "B": 4, "C": 2, "G": 0}
    h_zero = {k: 0 for k in h_given}          # UCS ke liye h = 0
    h_high_c = {"S": 5, "A": 4, "B": 4, "C": 10, "G": 0}  # overestimate test
    true_rem = {"S": 6, "A": 5, "B": 5, "C": 3, "G": 0}

    adm, edges = audit_heuristic(graph, h_given, true_rem)
    print("Admissible check:", adm)
    print("Consistency check (edge, h(u), cost+h(v), ok):")
    for row in edges:
        print(" ", row)

    print("\n--- A* (Given Heuristic) ---")
    r1 = run_search(graph, h_given, "S", "G")
    print("Path:", r1["path"], "| Cost:", r1["cost"])
    print("Popped (node, g, h, f):", r1["popped_order"])
    print("Expanded:", r1["expanded"], "| Count:", r1["expanded_count"])

    print("\n--- UCS (h = 0) ---")
    r2 = run_search(graph, h_zero, "S", "G")
    print("Path:", r2["path"], "| Cost:", r2["cost"])
    print("Popped (node, g, h, f):", r2["popped_order"])
    print("Expanded:", r2["expanded"], "| Count:", r2["expanded_count"])

    print("\n--- A* Overestimate (h[C] = 10) ---")
    r3 = run_search(graph, h_high_c, "S", "G")
    print("Path:", r3["path"], "| Cost:", r3["cost"])
    print("Popped (node, g, h, f):", r3["popped_order"])
    print("Expanded:", r3["expanded"], "| Count:", r3["expanded_count"])