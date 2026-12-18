from DLS import dls, graph

def iddfs(graph, start, goal, max_depth):
    for limit in range(max_depth + 1):
        print("limit: ", limit)
        result = dls(graph, start, goal, limit)
        if result is not None:
            return result
    return None

if __name__ == "__main__": 
    # Will run only if the code is directly called
    start_node = input("Enter the start node (A-G): ").strip().upper()
    goal_node = input("Enter the goal node (A-G): ").strip().upper()

    if start_node in graph and goal_node in graph:
        result = iddfs(graph, start_node, goal_node,len(graph))
        print("IDDFS Path:", result)
    else:
        print("Error: One or both nodes are not in the graph.")


