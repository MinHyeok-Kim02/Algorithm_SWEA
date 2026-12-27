import sys; sys.stdin = open('input.txt')
import heapq

def dijkstra(v):
    pq = []
    D[v] = 0
    heapq.heappush(pq, (D[v], v))

    while pq:
        weight, v = heapq.heappop(pq)

        if visited[v] == 1: continue

        visited[v] = 1

        if v == V:
            return D[v]

        for w in range(V+1):
            if adj_mat[v][w] and visited[w] == 0:
                if D[w] > D[v] + adj_mat[v][w]:
                    D[w] = D[v] + adj_mat[v][w]
                    heapq.heappush(pq, (D[w], w))


T = int(input())
for tc in range(1, T+1):
    V, E = map(int, input().split())
    adj_mat = [[0] * (V+1) for _ in range(V+1)]
    visited = [0] * (V+1)
    D = [float('inf')] * (V+1)

    for i in range(E):
        s, e, w = map(int, input().split())
        if adj_mat[s][e] == 0 or adj_mat[s][e] > w:
            adj_mat[s][e] = w

    print(f'#{tc} {dijkstra(0)}')