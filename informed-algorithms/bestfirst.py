import heapq


def best_first_search(graph, heuristics, start, goal):
   
    if start == goal:
        return [start]

    
    open_list = [(heuristics[start], [start])]
    open_set = {start}
    closed_set = set()

    while open_list:
        _, path = heapq.heappop(open_list)
        node = path[-1]
        open_set.discard(node)

        if node == goal:
            return path

        closed_set.add(node)

        for neighbor in graph.get(node, []):
            new_path = path + [neighbor]
            if neighbor == goal:
                return new_path
            if neighbor not in open_set and neighbor not in closed_set:
                heapq.heappush(open_list, (heuristics[neighbor], new_path))
                open_set.add(neighbor)

    return None



graph = {
    "S": ["A", "B"],
    "A": ["C", "D"],
    "B": ["E", "F"],
    "C": [],
    "D": [],
    "E": ["H"],
    "F": ["I", "G"],
    "H": [],
    "I": [],
    "G": [],
}

heuristics = {
    "S": 13,
    "A": 12,
    "B": 4,
    "C": 7,
    "D": 3,
    "E": 8,
    "F": 2,
    "H": 4,
    "I": 9,
    "G": 0,
}

if __name__ == "__main__":
    path = best_first_search(graph, heuristics, "S", "G")
    print("Best-First Search:", " -> ".join(path) if path else "No path found")
