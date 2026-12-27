import sys

sys.stdin = open("input.txt")

T = int(input())
for ts in range(1, T+1):
    N = int(input())
    a = list(map(int, input().split()))

    arr = [0] * (N)
    l = int(N / 2)

    # 내림차순으로 정렬
    for i in range(N-1):
        max_a = i
        for j in range(i+1, N):
            if a[max_a] < a[j]:
                max_a = j
        a[i], a[max_a] = a[max_a], a[i]

    #######################################
    # 홀수 인덱스에 a[i]값 입력
    for i in range(N):
        if i < l:
            arr[i*2] = a[i]
    # 짝수 인덱스에 a[i]값 입력
    step = 1
    for i in range(N):
        if i % 2 == 1:
            arr[i] = a[N-step]
            step += 1

    # arr[0:10]에 해당하는 값만큼 출력
    print(f"#{ts}", *arr[0:10])

