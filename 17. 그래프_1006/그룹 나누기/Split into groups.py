import sys; sys.stdin = open('input.txt')

def find(x):
    if parent[x] != x:
        parent[x] = find(parent[x])    # 경로 압축
    return parent[x]

def union(a, b):
    ra, rb = find(a), find(b)
    if ra != rb:
        parent[rb] = ra

T = int(input())
for tc in range(1, T+1):
    N, M = map(int, input().split())
    arr = list(map(int, input().split()))
    parent = list(range(N + 1))    # 처음엔 각자 자기 자신이 대표
    result = 0

    for i in range(M):
        union(arr[2*i], arr[2*i + 1])

    for i in range(1, N + 1):
        if find(i) == i:
            result += 1

    print(f'#{tc} {result}')
