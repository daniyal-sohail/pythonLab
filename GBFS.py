def gbfs(start, goal, n, tree, h, nodes):
    visited = [0] * n
    current = start
    visited[current] = 1

    print("GBFS Path:", end=" ")
    print(nodes[current], end=" ")

    while current != goal:
        next_node = -1
        min_h = float('inf')

        for i in range(n):
            if tree[current][i] == 1 and not visited[i]:
                if h[i] < min_h:
                    min_h = h[i]
                    next_node = i

        if next_node == -1:
            print("\nNo path found!")
            return

        current = next_node
        visited[current] = 1
        print(nodes[current], end=" ")

    print()


def main():
    n = 4
    nodes = ['A', 'B', 'C', 'D']

    tree = [
        # A B C D
        [0, 1, 1, 0],  # A
        [1, 0, 0, 1],  # B
        [1, 0, 0, 1],  # C
        [0, 1, 1, 0]   # D
    ]

    h = [7, 4, 3, 0]  # heuristic values to goal D
    start = 0  # A
    goal = 3   # D

    gbfs(start, goal, n, tree, h, nodes)


if __name__ == "__main__":
    main()
