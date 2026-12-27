import sys

sys.stdin = open("input.txt", "r")

T = 10
for test_case in range(1, T + 1):
    # dump크기 만큼 평탄화 작업
    dump = int(input())
    arr = list(map(int, input().split()))
    N = 100

    # max, min 값 구하는 함수
    def min_max():
        min_idx = max_idx = 0

        for i in range(N):
            # N만큼 순회하면서 현재의 arr 값과 max, min 값 비교하여 갱신
            if arr[i] < arr[min_idx]:
                min_idx = i

            if arr[i] > arr[max_idx]:
                max_idx = i
        # 함수 값 반환
        return min_idx, max_idx

    # 평탄화 작업하면서 높은 곳에서 낮은 곳으로 이동
    for i in range(dump):
        min_idx, max_idx = min_max()
        arr[min_idx] += 1
        arr[max_idx] -= 1

    # 평탄화 작업 후 최대, 최소 값을 구해서 차이 추출
    min_idx, max_idx = min_max()

    print(f"#{test_case} {arr[max_idx] - arr[min_idx]}")