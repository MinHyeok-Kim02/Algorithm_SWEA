import sys

sys.stdin = open("input.txt")

T = 10
for ts in range(1, T + 1):
    case_num = int(input())
    N = 100
    arr = [list(map(int, input().split())) for _ in range(N)]
    max_row = 0
    max_col = 0
    max_cross = 0
    l_cross = 0
    r_cross = 0

    for i in range(N):
        row = 0
        col = 0

        l_cross += arr[i][i]
        r_cross += arr[i][N - 1 - i]

        for j in range(N):
            row += arr[i][j]
            col += arr[j][i]

        if max_row < row:
            max_row = row
        if max_col < col:
            max_col = col
        if l_cross > r_cross:
            max_cross = l_cross
        else:
            max_cross = r_cross

    if max_row >= max_col and max_row >= max_cross:
        print(f"#{ts} {max_row}")
    elif max_col >= max_row and max_col >= max_cross:
        print(f"#{ts} {max_col}")
    else:
        print(f"#{ts} {max_cross}")
