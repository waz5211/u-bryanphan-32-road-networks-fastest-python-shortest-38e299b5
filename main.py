import os
from heapq import heappop, heappush


def main():
    names = os.listdir("/input")
    name = names[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    it = list(map(int, data.split()))
    p = 0
    t = it[p]
    p += 1
    out_lines = []
    append_line = out_lines.append
    pop = heappop
    push = heappush
    for _ in range(t):
        n = it[p]
        m = it[p + 1]
        s = it[p + 2]
        p += 3
        hubs = it[p:p + s]
        p += s
        adj = [[] for _ in range(n)]
        seg = it[p:p + 3 * m]
        p += 3 * m
        # Strided slices + zip build the packed adjacency (w<<13 | v,
        # valid since v < 5000 < 8192) faster than index arithmetic.
        # Self-loops can never improve a distance, so drop them here.
        for u, v, w in zip(seg[::3], seg[1::3], seg[2::3]):
            if u != v:
                adj[u].append((w << 13) | v)
        dist = [1 << 62] * n
        done = bytearray(n)
        heap = []
        for h in hubs:
            if dist[h]:
                dist[h] = 0
                heap.append(h)
        count = 0
        total = 0
        while heap:
            x = pop(heap)
            node = x & 8191
            if done[node]:
                continue
            done[node] = 1
            d = x >> 13
            count += 1
            total += d
            for e in adj[node]:
                v = e & 8191
                if done[v]:
                    continue
                nd = d + (e >> 13)
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd << 13) | v)
        append_line(f"{count} {total}")
    stem = name.rsplit(".", 1)[0]
    with open("/output/" + stem + ".out", "w") as f:
        f.write("\n".join(out_lines) + "\n")


main()
