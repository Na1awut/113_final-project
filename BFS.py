def read_graph(filename):
    with open(filename, "r") as file:
        n, m = map(int, file.readline().split())

        edges = []

        for i in range(m):
            u, v, w = map(int, file.readline().split())
            edges.append((u, v, w))
    return n, edges


def bfs(n, edges, start):
    graph = [[] for i in range(n)]
    for u, v, w in edges:
        graph[u].append(v)
        graph[v].append(u)

    visited = {start}
    queue = [start]
    order = []

    while queue:
        u = queue.pop(0)
        order.append(u)

        for v in graph[u]:
            if v not in visited:
                visited.add(v)
                queue.append(v)

    return order


if __name__ == "__main__":
    n, edges = read_graph("graph.txt")
    start = int(input("Enter start vertex: "))

    if start not in range(n):
        print("Invalid start vertex")
    else:
        order = bfs(n, edges, start)
        print("BFS:", " -> ".join(map(str, order)))
