import sys;sys.stdin = open('input.txt')

T = int(input())
for tc in range(1, T+1):
    N = int(input())
    arr = [list(map(int, input().split())) for _ in range(N)]
    result = 0

    for x in range(N):
        for y in range(N):
            # 시작점 제외
            if x == 0 and y == 0:
                continue

            elif x == 0:
                arr[x][y] += arr[x][y - 1]
            elif y == 0:
                arr[x][y] += arr[x - 1][y]
            else:
                arr[x][y] += min(arr[x - 1][y], arr[x][y - 1])

            # arr이의 오른쪽 끝 일때 result에 값 할당
            if x + 1 == N and y + 1 == N:
                result = arr[N - 1][N - 1]

    print(f"#{tc} {result}")