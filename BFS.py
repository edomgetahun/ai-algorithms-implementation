from collections import deque

graph = {
    "A": [("B", 1), ("C", 4)],
    "B": [("D", 2), ("E", 5)],
    "C": [("F", 3), ("G", 12)],
    "D": [("G", 7)],
    "E": [("G", 1)],
    "F": [("G", 2)],
    "G": [],
}

def bfs(graph, start, goal):
    queue = deque([[start]])          
    visited = {start}

    while queue:
        path = queue.popleft()        
        node = path[-1]

        if node == goal:
            return path

        for neighbor, _ in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(path + [neighbor])
    return None


if __name__ == "__main__":
    print("BFS:", bfs(graph, "A", "G"))