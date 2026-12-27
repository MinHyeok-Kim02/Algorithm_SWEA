import sys; sys.stdin = open('input.txt')

T = int(input())
for tc in range(1, T+1):
    N = int(input())
    works = [list(map(int, input().split())) for _ in range(N)]
    works.sort(key=lambda x: x[1])

    cnt = 0
    last_end = 0

    for s, e in works:
        if s >= last_end:
            cnt += 1
            last_end = e

    print(f'#{tc} {cnt}')