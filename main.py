#!/usr/bin/env python3
"""Dijkstra Blitz: graphs from stdin, one distance 0 -> n-1 per graph.
First integer is the graph count when it exactly frames the input;
otherwise graphs are read until EOF. Each graph: n m, then m lines u v w
(directed, positive weights). Early stop when n-1 settles. Stdlib only.
"""
import sys
from heapq import heappush, heappop

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data: return
    # decide framing
    def frames(start, count):
        i = start
        for _ in range(count):
            if i + 1 >= len(data): return False
            n, m = data[i], data[i+1]; i += 2 + 3 * m
            if i > len(data): return False
        return i == len(data)
    if frames(1, data[0]):
        i, total = 1, data[0]
    else:
        i, total = 0, None
    out = []; done = 0
    while i < len(data) and (total is None or done < total):
        n, m = data[i], data[i+1]; i += 2
        adj = [[] for _ in range(n)]
        for _ in range(m):
            u, v, w = data[i], data[i+1], data[i+2]; i += 3
            if 0 <= u < n and 0 <= v < n: adj[u].append((v, w))
        done += 1
        if n == 1:
            out.append("0"); continue
        INF = 1 << 62; dist = [INF] * n; dist[0] = 0; heap = [(0, 0)]; target = n - 1
        while heap:
            d, u = heappop(heap)
            if d != dist[u]: continue
            if u == target: break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]: dist[v] = nd; heappush(heap, (nd, v))
        out.append(str(-1 if dist[target] >= INF else dist[target]))
    sys.stdout.write("\n".join(out) + "\n")
if __name__ == "__main__":
    main()
