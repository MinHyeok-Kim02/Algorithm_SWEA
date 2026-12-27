import sys

sys.stdin = open("input.txt", "r")

T = int(input())
for test_case in range(1, T + 1):
    N = int(input())
    arr = list(map(int, input()))

    cnt = [0] * 10
    idx = 0

    for i in range(N):
        cnt[arr[i]] += 1

    for i in range(10):
        if cnt[idx] <= cnt[i]:
            idx = i

    print(f"#{test_case} {idx} {cnt[idx]}")