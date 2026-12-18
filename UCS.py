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
                print(path,node,cost)
                print("Heap: ", heap)
    return None, -1

if __name__ == "__main__": 
    # Will run only if the code is directly called
    start_node = input("Enter the start node (A-G): ").strip().upper()
    goal_node = input("Enter the goal node (A-G): ").strip().upper()

    if start_node in graph and goal_node in graph:
        result,cost = ucs(graph, start_node, goal_node)
        print("UCS Path:", result, "| cost =", cost)
    else:
        print("Error: One or both nodes are not in the graph.")

