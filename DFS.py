def dfs(node, n, tree, visited):
    print(node, end=" ")
    visited[node] = 1

    for i in range(n):
        if tree[node][i] == 1 and visited[i] == 0:
            dfs(i, n, tree, visited)


def main():
    n = 5
    tree = [
        [0, 1, 1, 0, 0],
        [1, 0, 0, 1, 1],
        [1, 0, 0, 0, 0],
        [0, 1, 0, 0, 0],
        [0, 1, 0, 0, 0]
    ]

    visited = [0] * n

    print("DFS Traversal:", end=" ")
    dfs(0, n, tree, visited)
    print()


if __name__ == "__main__":
    main()
