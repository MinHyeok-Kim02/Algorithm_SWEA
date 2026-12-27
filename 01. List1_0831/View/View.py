import sys

sys.stdin = open("input.txt", "r")

T = int(input())
for test_case in range(1, T + 1):
    N = int(input())
    arr = list(map(int, input().split()))
    result = 0

    # 좌우로 2칸씩 제외하고 확인하며 순회
    for i in range(2, N - 2):
        height = 0
        # i기준 좌우 -2~2범위 순회
        for j in range(-2, 3):
            # j가 0일때는 자기자신을 제외하고 height보다 크거나 같을때  조건 성립
            if arr[j + i] >= height and j != 0:
                # 높은 건물 크기
                height = arr[j + i]

        # 오른쪽으로 1, 2칸 건물보다 크고, 왼쪽으로 1, 2칸 건물보다 클때
        if arr[i] > arr[i + 1] and arr[i] > arr[i + 2]:
            if arr[i] > arr[i - 1] and arr[i] > arr[i - 2]:
                # 현재 건물 - 가장 높은 이웃 건물 높이를 Result에 누적
                result += arr[i] - height

    print(f"#{test_case} {result}")
