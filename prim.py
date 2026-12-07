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
