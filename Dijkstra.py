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
