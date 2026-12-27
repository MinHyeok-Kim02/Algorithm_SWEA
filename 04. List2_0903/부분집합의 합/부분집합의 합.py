import sys; sys.stdin = open('input.txt')
from itertools import combinations

T = int(input())
for tc in range(1, T+1):
    # N개의 원소, K개의 부분집합의 개수
    N, K = map(int, input().split())

    # 1부터 12까지의 숫자 집합
    A = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
    cnt = 0

    # 부분집합의 조합으로 생성
    for subset in combinations(A, N):
        total = 0
        # 부분집합이 총 몇개인지 누적
        for i in subset:
            total += i
        # 만약 누적된 값이 K과 같을 경우 cnt 증가
        if total == K:
            cnt += 1

    print(f"#{tc} {cnt}")