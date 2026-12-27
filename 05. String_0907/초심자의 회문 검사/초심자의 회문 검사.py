import sys

sys.stdin = open('input.txt')

T = int(input())
for ts in range(1, T+1):
    s = input()
    result = 0
    if s == s[::-1]:
        result = 1

    print(f"#{ts} {result}")
