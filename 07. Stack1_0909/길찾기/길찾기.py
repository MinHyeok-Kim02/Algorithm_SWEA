import sys; sys.stdin = open('input.txt')

def dfs(city_num):
    # 현재 목적지가 99인 경우 도달 성공으로 1을 반환
    if city_num == 99:
        return 1

    # dfs는 방문을 먼저 체크하고 수행 (필수)
    visited[city_num] = 1

    # 현재 위치에서 다음 도시를 방문할 수 있는 리스트
    for i in city[city_num]:
        # 우선적으로 방문을 한 적이 있는지 확인
        if not visited[i]:
            # 다음 도시로 이동해서 dfs 수행
            if dfs(i):
                return 1

    # 모든 도시를 시도하였을 때에 99에 도달하지 못하면 0으로 반환
    return 0

T = 10
for tc in range(1, T+1):
    N, M = map(int, input().split())
    l = 100

    # 100크기의 리스트 변수 생성
    city = [[] for _ in range(l)]
    # input 값 변수에 할당
    address = list(map(int, input().split()))

    # 0부터 address 크기만큼 2칸씩 건너뛰며 순회
    # 시작, 도착을 한 번에 처리
    for i in range(0, len(address), 2):
        # 시작 도시
        start = address[i]
        # 도착 도시
        end = address[i+1]
        # 인접 리스트로 시작 도시에서 도착 도시로 가는 길 추가
        city[start].append(end)

    # 방문 확인 초기화
    visited = [0] * l

    # 0번부터 시작하여 99를 도달하면 1을 반환하면 result에 1을 할당
    if dfs(0) == 1:
        result = 1
    # 도달하지 못한 경우 0으로 할당
    else:
        result = 0

    print(f"#{tc} {result}")