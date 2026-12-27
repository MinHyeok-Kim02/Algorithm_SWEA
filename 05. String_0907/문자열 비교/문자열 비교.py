import sys

sys.stdin = open("input.txt")

T = int(input())
for ts in range(1, T+1):
    s1 = input()
    s2 = input()

    result = 0

    for i in range(len(s2) - len(s1) + 1):
        flag = 1
        for j in range(len(s1)):
            if s2[i + j] != s1[j]:
                flag = 0
                break
        if flag == 1:
            result = 1
            break


    print(f"#{ts} {result}")