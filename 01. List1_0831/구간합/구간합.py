import sys

sys.stdin = open("input.txt", "r")

T = int(input())
for test_case in range(1, T + 1):
    N, M = map(int, input().split())
    Box = list(map(int, input().split()))

    total = 0
    # M의 크기만큼 리스트 순회하며 total 값 증가
    for i in range(M):
        total += Box[i]
    # total 값으로 변수 선언
    max_sum = total
    min_sum = total

    # M의 크기부터 N값 만큼 순회하면서 위에서 구해놓은
    # max, min값에 새로운 인덱스 값을 더하고 제일 먼저 들어온 값을 빼고 total에 할당
    for i in range(M, N):
        total = total + Box[i] - Box[i - M]

        # total과 비교하였을때 max, min 값 비교
        if total > max_sum:
            max_sum = total
        if total < min_sum:
            min_sum = total

    print(f"#{test_case} {max_sum - min_sum}")