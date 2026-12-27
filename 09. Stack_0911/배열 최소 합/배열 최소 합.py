import sys
sys.stdin = open('input.txt')

def perm(lev, cursum):
    global ans

    if ans < cursum:
        return

    if lev == N:
        if ans > cursum:
            ans = cursum
    else:
        for i in range(lev, N):
            path[i], path[lev] = path[lev], path[i]
            perm(lev + 1, cursum + arr[lev][path[lev]])
            path[i], path[lev] = path[lev], path[i]


T = int(input())
for tc in range(1, T + 1):
    N = int(input())
    arr = [list(map(int, input().split())) for _ in range(N)]
    path = list(range(N))
    ans = float('inf')
    perm(0, 0)

    print(f"#{tc} {ans}")