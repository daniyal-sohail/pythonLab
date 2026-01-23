def a_star(start, goal, graph, h):
    visited = set()
    g = {node: float('inf') for node in graph}
    g[start] = 0
    current = start

    print("A* Path:", end=" ")
    print(current, end=" ")

    while current != goal:
        visited.add(current)

        neighbors = [(neighbor, cost) for neighbor, cost in graph[current].items() if neighbor not in visited]
        if not neighbors:
            print("\nNo path found!")
            return

        # pick neighbor with smallest f = g + h
        next_node, cost = min(neighbors, key=lambda x: g[current] + x[1] + h[x[0]])
        g[next_node] = g[current] + cost
        current = next_node
        print(current, end=" ")

    print()


def main():
    # Graph with neighbors and their costs
    graph = {
        'A': {'B': 2, 'C': 3},
        'B': {'A': 2, 'D': 4},
        'C': {'A': 3, 'D': 4},
        'D': {'B': 4, 'C': 4}
    }

    # Heuristic to goal 'D'
    h = {'A': 7, 'B': 4, 'C': 3, 'D': 0}

    a_star('A', 'D', graph, h)


if __name__ == "__main__":
    main()
