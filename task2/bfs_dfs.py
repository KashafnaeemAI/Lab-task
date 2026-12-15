from collections import deque

# Graph from Section 3.2
graph = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F"],
    "D": [],
    "E": ["G"],
    "F": [],
    "G": []
}

def bfs(start, goal):
    queue = deque([(start, [start])])
    visited = {start}
    visit_order = []
    step = 1

    print("--- BFS Trace ---")
    while queue:
        frontier = [item[0] for item in queue]
        node, path = queue.popleft()
        visit_order.append(node)
        print(f"Step {step}: Popped = {node} | Path = {path} | Frontier before pop = {frontier}")
        step += 1

        if node == goal:
            return path, visit_order

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))

    return None, visit_order


def dfs(start, goal):
    stack = [(start, [start])]
    visited = set()
    visit_order = []
    step = 1

    print("\n--- DFS Trace ---")
    while stack:
        frontier = [item[0] for item in stack]
        node, path = stack.pop()

        if node in visited:
            continue

        visited.add(node)
        visit_order.append(node)
        print(f"Step {step}: Popped = {node} | Path = {path} | Frontier before pop = {frontier}")
        step += 1

        if node == goal:
            return path, visit_order

        # Reversed order so the first neighbor is popped first from stack
        for neighbor in reversed(graph[node]):
            if neighbor not in visited:
                stack.append((neighbor, path + [neighbor]))

    return None, visit_order


if __name__ == "__main__":
    bfs_path, bfs_order = bfs("A", "G")
    print("BFS Final Path:", bfs_path)
    print("BFS Visit Order:", bfs_order)

    dfs_path, dfs_order = dfs("A", "G")
    print("DFS Final Path:", dfs_path)
    print("DFS Visit Order:", dfs_order)