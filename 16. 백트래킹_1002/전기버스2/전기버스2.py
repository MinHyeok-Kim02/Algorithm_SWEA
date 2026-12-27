import sys; sys.stdin = open('input.txt')

T = int(input())
for tc in range(1, T+1):
    charge = list(map(int, input().split()))
    N = charge[0]
    result = 0

    pos = 1
    # 현재 배터리로 도달 가능한 마지막 정류장
    reach = 1 + charge[1]

    # 종점에 못 닿으면 교체 필요
    while reach < N:
        nxt, far = pos, reach
        # 현재 배터리로 갈 수 있는 정류장 중 '다음 도달 지점'이 가장 먼 곳 선택
        for j in range(pos + 1, reach + 1):
            if j + charge[j] > far:
                nxt, far = j, j + charge[j]
        pos, reach = nxt, far
        result += 1


    print(f'#{tc} {result}')