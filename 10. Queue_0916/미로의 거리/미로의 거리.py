import sys
sys.stdin = open('input.txt')

def bfs(i, j, N):
    visited = [[0] * N for _ in range(N)]
    q = []
    q.append([i, j])
    visited[i][j] = 1

    while q:
        ti, tj = q.pop(0)
        if maze[ti][tj] == 3:
            return visited[ti][tj] - 1 - 1
        for di, dj in [[0, 1], [1, 0], [0, -1], [-1, 0]]:
            wi, wj = ti + di, tj + dj
            if 0 <= wi < N and 0 <= wj < N and maze[wi][wj] != 1 and visited[wi][wj] == 0:
                q.append([wi, wj])
                visited[wi][wj] = visited[ti][tj] + 1
    return 0


T = int(input())
for tc in range(1, T+1):
    N = int(input())
    maze = [list(map(int, input())) for _ in range(N)]

    st_x = -1
    st_y = -1

    for i in range(N):
        for j in range(N):
            if maze[i][j] == 2:
                st_x, st_y = i, j
                break
        if st_x != -1 and st_y != -1:
            break

    result = bfs(st_x, st_y, N)
    print(f"#{tc} {result}")
