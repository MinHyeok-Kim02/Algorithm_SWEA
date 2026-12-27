import sys

sys.stdin = open('input.txt')

T = int(input())
for ts in range(1, T+1):
    # K는 한번에 이동할 수 있는 거리
    # N은 최대 이동거리
    # M은 충전기 갯수
    # bus_num은 충전기 위치
    K, N, M = map(int, input().split())
    bus_num = list(map(int, input().split()))

    # 변수 초기화
    arr = [0] * N
    result = 0
    step = 0

    # 각 충전소에 대한 위치 인덱스 값 추출
    for i in range(M):
        arr[bus_num[i]] += 1

    # 최대거리 만큼 순회
    for i in range(N):
        # 만약 step이 K값과 동일할 경우 더 이상 이동불가
        if K == step:
            found = False
            # 한번에 이동할 수 있는 거리만큼 순회
            for x in range(K):
                # i부터 거꾸로 순회하며 가장 가까운 충전소 탐색
                if arr[i - x] == 1:
                    # result 값 증가
                    result += 1
                    # 실제 충전 위치(i-x) 기준으로 거리 재설정
                    step = x
                    found = True
                    break
            # 만약 step이 초기화 되지 않은 경우
            if not found:
                # result 0으로 초기화
                result = 0
                break
        # step 수 증가
        step += 1

    print(f"#{ts} {result}")