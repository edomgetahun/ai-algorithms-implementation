from collections import deque


def _neighbors(graph, node):
    for item in graph.get(node, []):
        yield item[0] if isinstance(item, tuple) else item


def bds(graph, start, goal):
    
    if start == goal:
        return [start], start

    forward_queue = deque([start])
    backward_queue = deque([goal])

    forward_visited = {start: [start]}
    backward_visited = {goal: [goal]}

    while forward_queue and backward_queue:
       
        f_node = forward_queue.popleft()
        for neighbor in _neighbors(graph, f_node):
            if neighbor not in forward_visited:
                forward_visited[neighbor] = forward_visited[f_node] + [neighbor]
                forward_queue.append(neighbor)
                print(f_node,neighbor)
                print("Forward queue: ", forward_queue)
                if neighbor in backward_visited:
                    path = forward_visited[neighbor] + backward_visited[neighbor][:-1][::-1]
                    return path, neighbor

        
        b_node = backward_queue.popleft()
        for neighbor in _neighbors(graph, b_node):
            if neighbor not in backward_visited:
                backward_visited[neighbor] = backward_visited[b_node] + [neighbor]
                backward_queue.append(neighbor)
                print(b_node,neighbor)
                print("Back queue: ", backward_queue)
                if neighbor in forward_visited:
                    path = forward_visited[neighbor] + backward_visited[neighbor][:-1][::-1]
                    return path, neighbor

    return None



graph = {
    1: [2, 3],
    2: [1, 4, 5],
    3: [1, 6, 7],
    4: [2, 8],
    5: [2, 9],
    6: [3, 9],
    7: [3, 10],
    8: [4, 11],
    9: [5, 6, 12, 13],
    10: [7, 14],
    11: [8, 15],
    12: [9, 15],
    13: [9, 16],
    14: [10, 16],
    15: [11, 12],
    16: [13, 14],
}

if __name__ == "__main__":
    start_node = int(input("Enter the start node (1-16): "))
    goal_node = int(input("Enter the goal node (1-16): "))
    
    if start_node in graph and goal_node in graph:
        result = bds(graph, start_node, goal_node)
        if result:
            path, meeting_node = result
            print("BDS:", path, "| met at node =", meeting_node)
        else:
            print("BDS: No path found")
    else:
        print("Error: One or both nodes are not in the graph")


