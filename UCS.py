import heapq

graph = {
    "A": [("B", 1), ("C", 4)],
    "B": [("D", 2), ("E", 5)],
    "C": [("F", 3), ("G", 12)],
    "D": [("G", 7)],
    "E": [("G", 1)],
    "F": [("G", 2)],
    "G": [],
}

def ucs(graph, start, goal):
    heap = [(0, [start])]             
    visited = set()

    while heap:
        cost, path = heapq.heappop(heap)   
        node = path[-1]

        if node == goal:
            return path, cost

        if node in visited:
            continue
        visited.add(node)

        for neighbor, step_cost in graph[node]:
            if neighbor not in visited:
                heapq.heappush(heap, (cost + step_cost, path + [neighbor]))
    return None


if __name__ == "__main__":
    path, cost = ucs(graph, "A", "G")
    print("UCS:", path, "| cost =", cost)