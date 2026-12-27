import sys
sys.stdin = open('input.txt')

def dfs(x, y):
    global flag

    visited[x][y] = 1

    if arr[x][y] == 3:
        flag = 1

    for i in range(4):
        nx = x + dx[i]
        ny = y + dy[i]
        if 0 <= nx < N and 0 <= ny < N:
            if visited[nx][ny] == 0:
                if arr[nx][ny] == 0 or arr[nx][ny] == 3:
                    dfs(nx, ny)

T = int(input())
dx = [0, 1, 0, -1]
dy = [1, 0, -1, 0]

for tc in range(1, T+1):
    N = int(input())
    flag = 0

    arr = [list(map(int, input())) for _ in range(N)]
    visited = [[0] * N for _ in range(N)]

    for i in range(N):
        for j in range(N):
            if arr[i][j] == 2:
                x, y = i, j

    dfs(x, y)
    print(f"#{tc} {flag}")
