import sys
sys.stdin = open('input.txt')

T = int(input())
for tc in range(1, T+1):
    N = int(input())
    n = N // 10

    dp = [0] * (n + 1)

    for i in range(n+1):
        if i == 0 or i == 1:
            dp[i] = 1
        else:
            dp[i] = dp[i - 1] + 2 * dp[i - 2]

    print(f"#{tc} {dp[n]}")