import heapq
from collections import deque

# Weighted graph (Section 3.7) with added corridor C -> G
weighted_graph = {
    "A": [("B", 1), ("C", 2)],
    "B": [("D", 4), ("E", 1)],
    "C": [("F", 5), ("G", 10)],
    "D": [],
    "E": [("G", 1)],
    "F": [],
    "G": []
}

def calculate_cost(path):
    total_cost = 0
    for i in range(len(path) - 1):
        curr_node = path[i]
        next_node = path[i + 1]
        for neighbor, weight in weighted_graph[curr_node]:
            if neighbor == next_node:
                total_cost += weight
                break
    return total_cost


def ucs(start, goal):
    # Priority queue stores (cost, node, path)
    pq = [(0, start, [start])]
    visited_cost = {start: 0}
    processed_order = []

    while pq:
        cost, node, path = heapq.heappop(pq)

        if cost > visited_cost.get(node, float("inf")):
            continue

        processed_order.append((node, cost))

        if node == goal:
            return path, cost, processed_order

        for neighbor, weight in weighted_graph[node]:
            new_cost = cost + weight
            if new_cost < visited_cost.get(neighbor, float("inf")):
                visited_cost[neighbor] = new_cost
                heapq.heappush(pq, (new_cost, neighbor, path + [neighbor]))

    return None, float("inf"), processed_order


def bfs_weighted_topology(start, goal):
    queue = deque([(start, [start])])
    visited = {start}
    processed_order = []

    while queue:
        node, path = queue.popleft()
        processed_order.append(node)

        if node == goal:
            return path, processed_order

        for neighbor, _ in weighted_graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))

    return None, processed_order


if __name__ == "__main__":
    print("--- Edge Weights ---")
    for node, edges in weighted_graph.items():
        for neighbor, weight in edges:
            print(f"{node} -> {neighbor} : {weight}")

    ucs_path, ucs_cost, ucs_order = ucs("A", "G")
    verified_ucs_cost = calculate_cost(ucs_path)

    print("\n--- UCS Output ---")
    print("Processed Order (Node, Cost):", ucs_order)
    print("UCS Path:", ucs_path)
    print("UCS Hop Count:", len(ucs_path) - 1)
    print("UCS Cost:", ucs_cost, "| Verified Cost:", verified_ucs_cost)

    bfs_path, bfs_order = bfs_weighted_topology("A", "G")
    verified_bfs_cost = calculate_cost(bfs_path)

    print("\n--- BFS Comparison on Same Graph ---")
    print("BFS Processed Order:", bfs_order)
    print("BFS Path:", bfs_path)
    print("BFS Hop Count:", len(bfs_path) - 1)
    print("BFS Path Cost:", verified_bfs_cost)