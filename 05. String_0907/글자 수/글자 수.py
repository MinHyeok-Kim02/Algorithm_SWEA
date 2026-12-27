import sys

sys.stdin = open("input.txt")

T = int(input())
for ts in range(1, T+1):
    s1 = input()
    s2 = input()

    result = 0

    for i in range(len(s1)):
        cnt = 0
        for j in range(len(s2)):
            if s2[j] == s1[i]:
                cnt += 1

        if result < cnt:
            result = cnt

    print(f"#{ts} {result}")