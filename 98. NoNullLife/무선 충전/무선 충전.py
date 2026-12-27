import sys; sys.stdin = open('input.txt')

T = int(input())

dx = [0, 0, 1, 0, -1]
dy = [0, -1, 0, 1, 0]

for tc in range(1, T + 1):
    M, A = map(int, input().split())
    move_a = list(map(int, input().split()))
    move_b = list(map(int, input().split()))

    bcs = []
    for _ in range(A):
        x, y, c, p = map(int, input().split())
        bcs.append((x, y, c, p))

    ax, ay = 1, 1
    bx, by = 10, 10
    total = 0

    for t in range(M + 1):
        if t > 0:
            ax += dx[move_a[t - 1]];
            ay += dy[move_a[t - 1]]
            bx += dx[move_b[t - 1]];
            by += dy[move_b[t - 1]]

        ca = [i for i in range(A) if abs(ax - bcs[i][0]) + abs(ay - bcs[i][1]) <= bcs[i][2]]
        cb = [i for i in range(A) if abs(bx - bcs[i][0]) + abs(by - bcs[i][1]) <= bcs[i][2]]
        ca.append(-1)
        cb.append(-1)

        best = 0
        for i in ca:
            for j in cb:
                if i == j and i != -1:
                    s = bcs[i][3]
                else:
                    s = 0
                    if i != -1:
                        s += bcs[i][3]
                    if j != -1:
                        s += bcs[j][3]
                if s > best:
                    best = s
        total += best

    print("#{} {}".format(tc, total))