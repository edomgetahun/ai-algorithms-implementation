graph = {
    "A": [("B", 1), ("C", 4)],
    "B": [("D", 2), ("E", 5)],
    "C": [("F", 3), ("G", 12)],
    "D": [("G", 7)],
    "E": [("G", 1)],
    "F": [("G", 2)],
    "G": [],
} # The graph

def dls(graph, start, goal, limit):
    stack = [[start]] 
    # Stack using a list                
    visited = set()

    while stack:
        path = stack.pop()            
        node = path[-1]

        if node == goal:
            return path

        if len(path)-1 >= limit:
            continue

        if node in visited:
            continue
        visited.add(node)

        for neighbor, _ in reversed(graph[node]):
            # If a left node then pop and don't add back the 
            # visited path

            # If a node was visited it won't be added as well

            # Stack based so we are adding the first node
            # last to ensure LIFO
            if neighbor not in visited:
                stack.append(path + [neighbor])
                print(path,node)
                print("Stack is now:", stack)
    return None

if __name__ == "__main__": 
    # Will run only if the code is directly called
    start_node = input("Enter the start node (A-G): ").strip().upper()
    goal_node = input("Enter the goal node (A-G): ").strip().upper()
    limit = int(input("Enter the depth limit: "))

    if start_node in graph and goal_node in graph:
        result = dls(graph, start_node, goal_node,limit)
        print("DLS Path:", result)
    else:
        print("Error: One or both nodes are not in the graph.")

