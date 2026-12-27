import sys; sys.stdin = open('input.txt')

def inorder(v):
    if v <= N:
        global result
        inorder(2*v)
        result += tree[v]
        inorder(2*v+1)

T = 10
for tc in range(1, T+1):
    N = int(input())
    tree = [''] * (N+1)

    for i in range(N):
        temp = list(map(str, input().split()))
        tree[int(temp[0])] = temp[1]

    result = ''
    inorder(1)
    print(f"#{tc} {result}")