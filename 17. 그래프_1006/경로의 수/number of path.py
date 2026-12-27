import sys; sys.stdin = open('input.txt')

def dfs(v):
    global cnt

    if v == G:
        cnt += 1
        return

    for w in box[v]:
        if not visited[w]:
            visited[w] = True
            dfs(w)
            visited[w] = False

T = int(input())
for tc in range(1, T + 1):
    N, E = map(int, input().split())
    arr = list(map(int, input().split()))
    S, G = map(int, input().split())

    box = [[] for _ in range(N + 1)]

    for i in range(E):
        box[arr[2*i]].append(arr[2*i + 1])

    visited = [False] * (N + 1)
    visited[S] = True
    cnt = 0
    dfs(S)

    print(f'#{tc} {cnt}')