def read_graph(filename):
    with open(filename, "r") as file:
        n, m = map(int, file.readline().split())

        edges = []

        for i in range(m):
            u, v, w = map(int, file.readline().split())
            edges.append((u, v, w))
    return n, edges


def dijkstra(n, edges, start, end):
    graph = [[] for i in range(n)]
    for u, v, w in edges:
        if w < 0:
            raise ValueError("Dijkstra requires non-negative weights")
        graph[u].append((v, w))
        graph[v].append((u, w))

    inf = float('inf')
    dist = [inf] * n
    visited = [False] * n
    prev = [-1] * n
    dist[start] = 0

    for _ in range(n):
        u = -1
        best = inf
        for i in range(n):
            if not visited[i] and dist[i] < best:
                u = i
                best = dist[i]

        if u == -1 or u == end:
            break
        visited[u] = True

        for v, weight in graph[u]:
            if visited[v]:
                continue
            new_dist = dist[u] + weight
            if new_dist < dist[v]:
                dist[v] = new_dist
                prev[v] = u

    if dist[end] == inf:
        return inf, []

    path = []
    u = end
    while u != -1:
        path.append(u)
        u = prev[u]
    path.reverse()
    return dist[end], path


if __name__ == "__main__":
    n, edges = read_graph("graph.txt")
    start = int(input("Enter start vertex: "))
    end = int(input("Enter end vertex: "))

    if start not in range(n) or end not in range(n):
        print("Invalid start or end vertex")
    elif any(w < 0 for u, v, w in edges):
        print("Dijkstra requires non-negative weights")
    else:
        distance, path = dijkstra(n, edges, start, end)
        if not path:
            print('ไม่พบเส้นทาง')
        else:
            print('ระยะทาง:', distance)
            print('เส้นทาง:', ' -> '.join(map(str, path)))
