import sys
sys.stdin = open('input.txt')

def enq(n):
    global last_node
    last_node += 1
    heap[last_node] = n
    c = last_node
    p = c // 2
    while p and heap[p] > heap[c]:
        heap[p], heap[c] = heap[c], heap[p]
        c = p
        p = c // 2

T = int(input())
for tc in range(1, T+1):
    N = int(input())
    arr = list(map(int, input().split()))

    heap = [0] * (N + 1)
    last_node = 0

    for x in arr:
        enq(x)

    result = 0
    c = last_node
    while c // 2 > 0:
        c //= 2
        result += heap[c]

    print(f"#{tc} {result}")