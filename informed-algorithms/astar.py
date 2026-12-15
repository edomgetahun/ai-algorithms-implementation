import heapq


def a_star_search(graph, heuristics, start, goal):
    
    open_list = [(heuristics[start], 0, [start])]
    best_g = {start: 0}
    closed_set = set()

    while open_list:
        _, g_cost, path = heapq.heappop(open_list)
        node = path[-1]

        if node == goal:
            return path, g_cost

        if node in closed_set:
            continue
        closed_set.add(node)

        for neighbor, step_cost in graph.get(node, []):
            new_g = g_cost + step_cost
            if neighbor in closed_set and new_g >= best_g.get(neighbor, float("inf")):
                continue

            if new_g < best_g.get(neighbor, float("inf")):
                best_g[neighbor] = new_g
                f_cost = new_g + heuristics[neighbor]
                heapq.heappush(open_list, (f_cost, new_g, path + [neighbor]))

    return None


graph = {
    "S": [("A", 1), ("G", 10)],
    "A": [("B", 2), ("C", 1)],
    "B": [("D", 5)],
    "C": [("D", 3), ("G", 4)],
    "D": [("G", 2)],
    "G": [],
}

heuristics = {
    "S": 5,
    "A": 3,
    "B": 4,
    "C": 2,
    "D": 6,
    "G": 0,
}

if __name__ == "__main__":
    result = a_star_search(graph, heuristics, "S", "G")
    if result:
        path, cost = result
        print("A* Search:", " -> ".join(path), "| cost =", cost)
    else:
        print("A* Search: No path found")
