import sys; sys.stdin = open('input.txt')

T = int(input())
for tc in range(1, T+1):
    container_c, truck_c = map(int, input().split())
    container_w = sorted(map(int, input().split()), reverse=True)
    truck_w = sorted(map(int, input().split()), reverse=True)

    used = [False] * container_c
    result = 0

    for cap in truck_w:
        for i in range(container_c):
            if not used[i] and container_w[i] <= cap:
                used[i] = True
                result += container_w[i]
                break

    print(f"#{tc} {result}")