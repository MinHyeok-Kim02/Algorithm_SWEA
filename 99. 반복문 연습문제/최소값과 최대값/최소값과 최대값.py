import sys; sys.stdin = open('input.txt')

T = int(input())
for tc in range(1, T+1):
    n = int(input())
    num = list(map(int, input().split()))
    min_idx = num.index(min(num))
    max_idc = len(num) - 1 - num[::-1].index(max(num))
    if max_idc > min_idx:
        print(f"#{tc} {max_idc - min_idx}")
    else:
        print(f"#{tc} {min_idx - max_idc}")