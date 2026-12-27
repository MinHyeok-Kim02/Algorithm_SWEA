import sys
sys.stdin = open('input.txt')

T = int(input())
for tc in range(1, T+1):
    cnt = int(input())
    num = list(map(int, input().split()))
    odd_cnt, even_cnt = 0, 0

    for i in range(cnt):
        if num[i] % 2 == 1:
            odd_cnt += 1
        else:
            even_cnt += 1

    print(f"#{tc} {even_cnt} {odd_cnt}")
