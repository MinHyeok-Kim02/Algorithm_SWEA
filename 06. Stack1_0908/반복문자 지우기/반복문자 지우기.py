import sys
sys.stdin = open('input.txt')

T = int(input())
for tc in range(1, T+1):
    txt = input()
    stack = []

    for i in txt:
        if not stack or i != stack[-1]:
            stack.append(i)
        else:
            stack.pop()

    print(f"#{tc} {len(stack)}")