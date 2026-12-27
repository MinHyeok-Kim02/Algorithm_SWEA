import sys

sys.stdin = open("input.txt", "r")

T = int(input())
for test_case in range(1, T + 1):
    N = int(input())
    arr = [list(map(int, input().split())) for _ in range(N)]

    result = 0
    for i in range(N):
        result += arr[i][i] + arr[i][N-1-i]

    # 가운데 중첩되는 부분 제거 (짝수가 아닐 때 예외처리 진행)
    if N % 2:
        result -= arr[N // 2][N // 2]

    print(f"#{test_case} {result}")

