import sys

sys.stdin = open('input.txt')

ref = ["ZRO", "ONE", "TWO", "THR", "FOR", "FIV", "SIX", "SVN", "EGT", "NIN"]

T = int(input())
for ts in range(1, T+1):
    N = int(input())
    arr = list(map(str, input().split()))
    l = 10
    result = [0] * l

    for i in range(N):
        for j in range(l):
            if ref[j] == arr[i]:
                result[j] += 1

    print(f"#{ts}")

    for i in range(l):
        for j in range(result[i]):
            print(ref[i], end=' ')

    print()