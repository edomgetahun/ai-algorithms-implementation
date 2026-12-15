graph = {
    "A": [("B", 1), ("C", 4)],
    "B": [("D", 2), ("E", 5)],
    "C": [("F", 3), ("G", 12)],
    "D": [("G", 7)],
    "E": [("G", 1)],
    "F": [("G", 2)],
    "G": [],
}

def dfs(graph, start, goal):
    stack = [[start]]                 
    visited = set()

    while stack:
        path = stack.pop()            
        node = path[-1]

        if node == goal:
            return path

        if node in visited:
            continue
        visited.add(node)

        for neighbor, _ in reversed(graph[node]):
            if neighbor not in visited:
                stack.append(path + [neighbor])
    return None


if __name__ == "__main__":
    print("DFS:", dfs(graph, "A", "G"))