import sys

sys.stdin = open("input.txt")

T = int(input())
for ts in range(1, T+1):
    N, M = map(int, input().split())
    arr = [list(map(int, input().split())) for _ in range(N)]
    result = 0

    for i in range(N - M + 1):
        for j in range(N - M + 1):
            temp = 0
            for x in range(M):
                for y in range(M):
                    ni, nj = i + x, j + y
                    temp += arr[ni][nj]

            if result < temp:
                result = temp


    print(f"#{ts} {result}")