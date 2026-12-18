from collections import deque
# We imported a deque data structure to use
# as a queue based BFS

graph = {
    "A": [("B", 1), ("C", 4)],
    "B": [("D", 2), ("E", 5)],
    "C": [("F", 3), ("G", 12)],
    "D": [("G", 7)],
    "E": [("G", 1)],
    "F": [("G", 2)],
    "G": [],
} # The graph it self

def bfs(graph, start, goal):
    queue = deque([[start]]) 
    # Placing a list inside a list to later be able
    # print out the list of nodes to reach
    # the goal node

    visited = {start}

    while queue:
        path = queue.popleft() 
        # Poping the first list in the queue         
        node = path[-1] 
        # Take the node which in theory is the first
        # node from the previous visit

        if node == goal:
            return path # Check if it is the goal node 

        for neighbor, _ in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(path + [neighbor]) 
                # Append the child node of the current node
                # While tracking whether they are visited

                print(queue, node)
    return None


if __name__ == "__main__":
    print("BFS:", bfs(graph, "A", "G"))
