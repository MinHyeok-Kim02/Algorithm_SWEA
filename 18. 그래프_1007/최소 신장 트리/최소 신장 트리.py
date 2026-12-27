import sys; sys.stdin = open('input.txt')
import heapq

def prim(v):
    pq = []
    D[v] = 0
    total = 0
    heapq.heappush(pq, (D[v], v))

    while pq:
        weight, v = heapq.heappop(pq)

        if visited[v] == 1: continue
        visited[v] = 1
        total += weight

        for w, wt in adj_lst[v]:
            if visited[w] == 0 and wt < D[w]:
                D[w] = wt
                heapq.heappush(pq, (D[w], w))

    return total

T = int(input())
for tc in range(1, T+1):
    V, E = map(int, input().split())
    adj_lst = [[] for _ in range(V+1)]
    visited = [0] * (V+1)
    D = [float('inf')] * (V+1)

    for i in range(E):
        s, e, w = map(int, input().split())
        adj_lst[s].append((e, w))
        adj_lst[e].append((s, w))

    print(f'#{tc} {prim(0)}')