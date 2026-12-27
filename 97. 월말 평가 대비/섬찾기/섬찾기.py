import sys; sys.stdin = open('input.txt')

def bfs(r, c):
    q = [(r, c)]
    visited[r][c] = 1

    while q:
        r, c = q.pop(0)
        for i in range(4):
            nr = r + dr[i]
            nc = c + dc[i]
            if 0 <= nr < N and 0 <= nc < M:
                if visited[nr][nc] == 0:
                    if arr[nr][nc] == 'L':
                        q.append((nr, nc))
                        visited[nr][nc] = 1


dr = [0, 1, 0, -1]
dc = [1, 0, -1, 0]
T = int(input())
for tc in range(1, T + 1):
    N, M = map(int, input().split())
    arr = [list(map(str, input())) for _ in range(N)]
    visited = [[0] * M for _ in range(N)]

    ans = 0
    for i in range(N):
        for j in range(M):
            if visited[i][j] == 0 and arr[i][j] == 'L':
                bfs(i, j)
                ans += 1

    print(f'#{tc} {ans}')