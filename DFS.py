def read_graph(filename):
    with open(filename, "r") as file:
        n, m = map(int, file.readline().split())

        edges = []

        for i in range(m):
            u, v, w = map(int, file.readline().split())
            edges.append((u, v, w))
    return n, edges


def dfs(n, edges, start):
    graph = [[] for i in range(n)]
    for u, v, w in edges:
        graph[u].append(v)
        graph[v].append(u)

    visited = set()
    order = []

    def visit(u):
        visited.add(u)
        order.append(u)

        for v in graph[u]:
            if v not in visited:
                visit(v)

    visit(start)
    return order


if __name__ == "__main__":
    n, edges = read_graph("graph.txt")
    start = int(input("Enter start vertex: "))

    if start not in range(n):
        print("Invalid start vertex")
    else:
        order = dfs(n, edges, start)
        print("DFS:", " -> ".join(map(str, order)))
