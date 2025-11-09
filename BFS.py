def bfs(start, n, tree):
    visited = [0] * n
    queue = []

    visited[start] = 1
    queue.append(start)

    print("BFS Traversal:", end=" ")

    while queue:
        node = queue.pop(0)
        print(node, end=" ")

        for i in range(n):
            if tree[node][i] == 1 and visited[i] == 0:
                queue.append(i)
                visited[i] = 1

    print()


def main():
    n = 5
    tree = [
        # 0 1 2 3 4
        [0, 1, 1, 0, 0],
        [1, 0, 0, 1, 1],
        [1, 0, 0, 0, 0],
        [0, 1, 0, 0, 0],
        [0, 1, 0, 0, 0]
    ]

    bfs(0, n, tree)


if __name__ == "__main__":
    main()
