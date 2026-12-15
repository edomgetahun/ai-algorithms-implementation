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

print("DLS (limit=1):", dls(graph, "A", "G", 1))
print("DLS (limit=2):", dls(graph, "A", "G", 2))