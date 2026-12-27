import sys

sys.stdin = open("min max_input.txt", "r")

T = int(input())
# 여러개의 테스트 케이스가 주어지므로, 각각을 처리합니다.
for test_case in range(1, T + 1):

    N = int(input())
    arr = list(map(int, input().split()))

    max_idx = 0
    min_idx = arr[0]

    for i in range(0, N):
        if max_idx <= arr[i]:
            max_idx = arr[i]

    for i in range(0, N):
        if min_idx >= arr[i]:
            min_idx = arr[i]

    result = max_idx - min_idx

    print(f"#{test_case} {result}")