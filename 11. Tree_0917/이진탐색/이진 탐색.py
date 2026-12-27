import sys
sys.stdin = open('input.txt')

def Binary_Search(t):
    global cnt
    if t <= N:
        Binary_Search(t * 2)
        cnt += 1
        Node[t] = cnt
        Binary_Search(t * 2 + 1)

T = int(input())
for tc in range(1, T+1):
    N = int(input())

    Node = [0] * (N+1)
    cnt = 0

    Binary_Search(1)

    print(f"#{tc} {Node[1]} {Node[N//2]}")