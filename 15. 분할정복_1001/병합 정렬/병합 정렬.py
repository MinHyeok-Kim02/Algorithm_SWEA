import sys; sys.stdin = open('input.txt')

def merge_sort(lo, hi):
    global cnt

    if hi - lo <= 1:
        return

    mid = (lo + hi) // 2
    merge_sort(lo, mid)
    merge_sort(mid, hi)

    # 왼쪽 마지막 원소 > 오른쪽 마지막 원소
    if arr[mid - 1] > arr[hi - 1]:
        cnt += 1

    # 이미 정렬된 상태면 병합 생략
    if arr[mid - 1] <= arr[mid]:
        return

    # 왼쪽만 복사하고 오른쪽은 제자리에서 사용
    left = arr[lo:mid]
    i, j, k = 0, mid, lo
    ln = len(left)

    while i < ln and j < hi:

        if left[i] <= arr[j]:
            arr[k] = left[i]
            i += 1
        else:
            arr[k] = arr[j]
            j += 1

        k += 1

    # 남은 왼쪽 원소를 채움 (남은 오른쪽은 이미 제자리)
    if i < ln:
        arr[k:k + ln - i] = left[i:]


T = int(input())
for tc in range(1, T + 1):
    N = int(input())
    arr = list(map(int, input().split()))
    cnt = 0
    merge_sort(0, N)
    print(f"#{tc} {arr[N // 2]} {cnt}")