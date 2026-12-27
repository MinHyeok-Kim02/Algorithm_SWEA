import sys
sys.stdin = open('input.txt')

def pre_order(t):
    global cnt
    if t:
        cnt += 1
        pre_order(left[t])
        pre_order(right[t])

T = int(input())
for tc in range(1, T+1):
    E, N = map(int, input().split())
    V = E + 1

    arr = list(map(int, input().split()))
    left = [0] * (V+1)
    right = [0] * (V+1)

    for i in range(E):
        p, c = arr[i*2], arr[i*2+1]
        if left[p] == 0:
            left[p] = c
        else:
            right[p] = c

    cnt = 0
    pre_order(N)
    print(f"#{tc} {cnt}")