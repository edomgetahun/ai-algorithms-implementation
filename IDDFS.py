graph = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F", "G"],
    "D": ["G"],
    "E": ["G"],
    "F": ["G"],
    "G": [],
}

def dls(graph, start, goal, limit):
    def search(path):
        node = path[-1]
        depth = len(path) - 1

        if node == goal:
            return path

        if depth == limit:
            return None

        for neighbor in graph[node]:
            if neighbor not in path:
                result = search(path + [neighbor])
                if result is not None:
                    return result
        return None

    return search([start])

def iddfs(graph, start, goal, max_depth=10):
    for limit in range(max_depth + 1):   
        path = dls(graph, start, goal, limit)
        if path is not None:
            return path, limit
    return None

path, depth = iddfs(graph, "A", "G")
print("IDDFS:", path, "| found at depth =", depth)