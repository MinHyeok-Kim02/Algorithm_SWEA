import sys
sys.stdin = open("input.txt")

T = int(input())
for tc in range(1, T+1):
    cnt = int(input())
    l = 100
    ladder = []

    # 사다리 100x100 2차원 리스트 만들기
    for i in range(l):
        climb = list(map(int, input().split()))
        ladder.append(climb)

    # 1. 도착점 '2'찾기
    x, y = 0, 0
    for i in range(l):
        for j in range(l):
            if ladder[i][j] == 2:
                x, y = i, j

    # 2. 위로 이동하며 좌우 탐색
    while x != 0:
        # 현재 기준에서 왼쪽이 1인지 확인 (벗어나지 않으면서)
        if y > 0 and ladder[x][y - 1] == 1:
            while y > 0 and ladder[x][y - 1] == 1:
                y -= 1
        # 현재 기준에서 오른쪽이 1인지 확인 (벗어나지 않으면서)
        elif y < 99 and ladder[x][y + 1] == 1:
            while y < 99 and ladder[x][y + 1] == 1:
                y += 1
        # 한 칸씩 위로 올라갈 때마다 감소
        x -= 1

    print(f"#{cnt} {y}")