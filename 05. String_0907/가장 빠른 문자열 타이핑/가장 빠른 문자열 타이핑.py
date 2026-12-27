import sys

sys.stdin = open("input.txt")

T = int(input())
for ts in range(1, T+1):
    n, m = map(str, input().split())

    cnt = 0
    i = 0
    result = 0

    while i < len(n) - len(m) + 1:
        flag = True
        for j in range(len(m)):
            if n[i+j] != m[j]:
                flag = False
                break
        if flag:
            cnt += 1
            i = i + len(m) - 1

        i += 1

    result = len(n) - len(m) * cnt + cnt

    print(f"#{ts} {result}")