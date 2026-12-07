def dijkstra(p, l, r, l_w, r_w, start, end):
    n = len(p)
    inf = float('inf')
    dist = [inf] * n
    visited = [False] * n
    prev = [-1] * n
    dist[start] = 0

    for _ in range(n):
        # หา node ที่ยังไม่ได้เลือกและมีระยะสะสมน้อยที่สุด
        u = -1
        best = inf
        for i in range(n):
            if not visited[i] and dist[i] < best:
                u = i
                best = dist[i]

        if u == -1 or u == end:
            break
        visited[u] = True

        # ลองเดินจาก u ไปหาลูกทั้งสองฝั่ง
        for v, weight in ((l[u], l_w[u]), (r[u], r_w[u])):
            if v == -1 or visited[v]:
                continue
            new_dist = dist[u] + weight
            if new_dist < dist[v]:
                dist[v] = new_dist
                prev[v] = u

    if dist[end] == inf:
        return inf, []

    # ไล่ย้อนจากปลายทาง แล้วกลับลำดับให้เริ่มจากต้นทาง
    path = []
    u = end
    while u != -1:
        path.append(p[u])
        u = prev[u]
    path.reverse()
    return dist[end], path


def find(parent, x):
    # Path Compression
    if parent[x] != x:
        parent[x] = find(parent, parent[x])

    return parent[x]


def union(parent, rank, x, y):
    root_x = find(parent, x)
    root_y = find(parent, y)

    # อยู่กลุ่มเดียวกัน ไม่สามารถเลือกเส้นนี้ได้
    if root_x == root_y:
        return False

    # Union by Rank
    if rank[root_x] < rank[root_y]:
        parent[root_x] = root_y

    elif rank[root_x] > rank[root_y]:
        parent[root_y] = root_x

    else:
        parent[root_y] = root_x
        rank[root_x] += 1

    return True


def kruskal(n, edges):
    parent = list(range(n))
    rank = [0] * n

    mst = []
    total_weight = 0

    # เรียงเส้นเชื่อมตามน้ำหนัก
    sorted_edges = sorted(edges, key=lambda edge: edge[2])

    for u, v, w in sorted_edges:

        # เลือกเส้นเชื่อมเมื่อไม่เกิดวงจร
        if union(parent, rank, u, v):

            mst.append((u, v, w))
            total_weight += w

            # MST มี N-1 เส้น
            if len(mst) == n - 1:
                break

    # ตรวจสอบว่ากราฟเชื่อมต่อครบหรือไม่
    if len(mst) != n - 1:
        print("Graph is disconnected.")
        print("No complete MST exists.")
        return

    print("=== Kruskal Algorithm ===")

    for u, v, w in mst:
        print(f"({u}, {v}) Weight: {w}")

    print("Total MST Weight:", total_weight)

    return mst, total_weight


# ส่วนที่ 1 อ่านข้อมูลจากไฟล์
def read_graph(filename):
    with open(filename, "r") as file:
        n, m = map(int, file.readline().split())

        edges = []

        for i in range(m):
            u, v, w = map(int, file.readline().split())
            edges.append((u, v, w))
    return n, edges


# ส่วนที่ 2 Prim's Algorithm
def prim(n, edges, start):
    visited = {start}
    mst = []
    total_weight = 0

    while len(visited) < n:
        min_weight = float("inf")
        selected_edge = None

        for u, v, w in edges:

            if u in visited and v not in visited:
                if w < min_weight:
                    min_weight = w
                    selected_edge = (u, v, w)

            elif v in visited and u not in visited:
                if w < min_weight:
                    min_weight = w
                    selected_edge = (v, u, w)

        if selected_edge is None:
            return None, None

        u, v, w = selected_edge

        visited.add(v)
        mst.append(selected_edge)
        total_weight += w

    return mst, total_weight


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


choice = 0
while choice != 6:
    choice = int(input("กด 1:DFS\nกด 2:BFS\nกด 3:Dijkstra\nกด 4:Prim\nกด 5:Kruskal\nกด 6:ออกจากโปรแกรม\nตัวเลือกที่เลือก : "))
    if choice == 6:
        continue

    elif choice == 1:
        n, edges = read_graph("graph.txt")
        start = int(input("Enter start vertex: "))

        if start not in range(n):
            print("Invalid start vertex")
        else:
            order = dfs(n, edges, start)
            print("DFS:", " -> ".join(map(str, order)))

    elif choice == 2:
        n, edges = read_graph("graph.txt")
        start = int(input("Enter start vertex: "))

        if start not in range(n):
            print("Invalid start vertex")
        else:
            order = bfs(n, edges, start)
            print("BFS:", " -> ".join(map(str, order)))

    elif choice == 3:
        #           A   B   C   D
        p   =     ['A', 'B', 'C', 'D']
        l   =     [ 1,   3,   3,  -1]  # index ลูกซ้าย (-1 คือไม่มีลูก)
        r   =     [ 2,  -1,  -1,  -1]  # index ลูกขวา
        l_w =     [ 2,   2,   5,   0]  # น้ำหนักเส้นไปลูกซ้าย
        r_w =     [ 1,   0,   0,   0]  # น้ำหนักเส้นไปลูกขวา

        if __name__ == '__main__':
            distance, path = dijkstra(p, l, r, l_w, r_w, start=0, end=3)
            print('ระยะทาง:', distance)
            print('เส้นทาง:', ' -> '.join(path))

    elif choice == 4:
        # ส่วนที่ 3 รับข้อมูลและแสดงผล
        n, edges = read_graph("graph.txt")

        start = int(input("Enter start vertex: "))

        if start not in range(n):
            print("Invalid start vertex")

        else:
            mst, total = prim(n, edges, start)

            if mst is None:
                print("Graph is disconnected")

            else:
                print("\nPrim's Algorithm")
                print("Minimum Spanning Tree:")

                for u, v, w in mst:
                    print(f"{u} -> {v} : Weight = {w}")

                print("Total weight =", total)

    elif choice == 5:
        n, edges = read_graph("graph.txt")
        kruskal(n, edges)
