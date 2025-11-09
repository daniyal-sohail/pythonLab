def ucs(start, goal, tree, edge_costs, nodes):
    visited = set()
    g = [float('inf')] * len(nodes)
    g[start] = 0
    current = start
    visited.add(current)

    print("UCS Path:", end=" ")
    print(nodes[current], end=" ")

    while current != goal:
        # find unvisited neighbors
        neighbors = [i for i, connected in enumerate(tree[current]) if connected and i not in visited]
        if not neighbors:
            print("\nNo path found!")
            return

        # pick neighbor with smallest path cost g
        next_node = min(neighbors, key=lambda x: g[current] + edge_costs[current][x])
        g[next_node] = g[current] + edge_costs[current][next_node]
        current = next_node
        visited.add(current)
        print(nodes[current], end=" ")

    print()


def main():
    nodes = ['A', 'B', 'C', 'D']
    tree = [
        [0, 1, 1, 0],
        [1, 0, 0, 1],
        [1, 0, 0, 1],
        [0, 1, 1, 0]
    ]
    edge_costs = [
        [0, 2, 3, float('inf')],
        [2, 0, float('inf'), 4],
        [3, float('inf'), 0, 4],
        [float('inf'), 4, 4, 0]
    ]
    start = 0
    goal = 3

    ucs(start, goal, tree, edge_costs, nodes)


if __name__ == "__main__":
    main()
