import sys; sys.stdin = open('input.txt')

T = int(input())
for tc in range(1, T+1):
    s, e = map(int, input().split())

    print(f"#{tc}")

    if s < e:
        for i in range(s, e+1):
            for j in range(1, 10):
                step = "\n" if j % 3 == 0 else "   "
                print(f"{i} * {j} = {i * j:2d}", end=step)
            print()
    else:
        for i in reversed(range(e, s+1)):
            for j in range(1, 10):
                step = "\n" if j % 3 == 0 else "   "
                print(f"{i} * {j} = {i * j:2d}", end=step)
            print()