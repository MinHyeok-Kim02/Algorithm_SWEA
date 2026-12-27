import sys; sys.stdin = open('input.txt')

T = int(input())
for tc in range(1, T+1):
    # 4방향 탐색 + heapq로 풀이 필요