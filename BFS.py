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
    # Will run only if the code is directly called
    start_node = input("Enter the start node (A-G): ").strip().upper()
    goal_node = input("Enter the goal node (A-G): ").strip().upper()

    if start_node in graph and goal_node in graph:
        result = bfs(graph, start_node, goal_node)
        print("BFS Path:", result)
    else:
        print("Error: One or both nodes are not in the graph.")
