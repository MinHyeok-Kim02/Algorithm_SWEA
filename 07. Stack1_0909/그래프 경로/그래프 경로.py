import sys
sys.stdin = open('input.txt')

def dfs(v):

    visit[v] = 1

    for i in graph[v]:
        if visit[i] == 0:
            dfs(i)

T = int(input())
for tc in range(1, T+1):
    X, Y = map(int, input().split())
    graph = [[] for _ in range(X+1)]
    visit = [0] * (X+1)

    for i in range(Y):
        s, e = map(int, input().split())
        graph[s].append(e)

    S, G = map(int, input().split())
    dfs(S)

    print(f"#{tc} {visit[G]}")