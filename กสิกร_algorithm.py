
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