# Graph from Section 3.2 (Root A is at depth 0)
graph = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F"],
    "D": [],
    "E": ["G"],
    "F": [],
    "G": []
}

def dls(node, goal, limit, depth=0, path=None):
    if path is None:
        path = [node]

    if node == goal:
        return "FOUND", path

    # Stop when depth limit is reached
    if depth == limit:
        if len(graph[node]) > 0:
            return "CUTOFF", None
        else:
            return "FAILURE", None

    cutoff_happened = False

    for neighbor in graph[node]:
        # Path-local cycle check
        if neighbor in path:
            continue

        status, result_path = dls(neighbor, goal, limit, depth + 1, path + [neighbor])

        if status == "FOUND":
            return "FOUND", result_path
        elif status == "CUTOFF":
            cutoff_happened = True

    if cutoff_happened:
        return "CUTOFF", None
    return "FAILURE", None


def iddfs(start, goal, max_depth):
    tried_limits = []
    for limit in range(max_depth + 1):
        tried_limits.append(limit)
        status, path = dls(start, goal, limit)
        print(f"  Depth Limit {limit} -> Status: {status}, Path: {path}")
        if status == "FOUND":
            return "FOUND", path, tried_limits

    return "CUTOFF", None, tried_limits


if __name__ == "__main__":
    limits = [1, 2, 3, 4]

    print("--- DLS Results ---")
    for lim in limits:
        status, path = dls("A", "G", lim)
        print(f"Limit = {lim} | Status = {status} | Path = {path}")

    print("\n--- IDDFS Results ---")
    for max_lim in limits:
        print(f"Running IDDFS with max limit = {max_lim}:")
        status, path, tried = iddfs("A", "G", max_lim)
        print(f"Final Result (max_limit={max_lim}): {status}, Path = {path}, Limits Tried = {tried}\n")