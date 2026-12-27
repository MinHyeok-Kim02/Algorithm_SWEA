import sys

sys.stdin = open('input.txt')

T = int(input())
for ts in range(1, T+1):
    N = int(input())
    s = list(map(int, input().split()))
    result = 0

    for i in range(N):
        result += s[i]

    print(f"#{ts} {result} {result / N:.1f}")