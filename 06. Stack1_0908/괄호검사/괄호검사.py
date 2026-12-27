import sys
sys.stdin = open('input.txt')

T = int(input())
for tc in range(1, T+1):

    txt = input()

    top = -1
    stack = [0] * 100

    ans = 1
    for x in txt:
        if x == '(':
            top += 1
            stack[top] = x
        elif x == ')':
            if top == -1 or stack[top] != '(':
                ans = 0
                break
            else:
                top -= 1
        if x == '{':
            top += 1
            stack[top] = x
        elif x == '}':
            if top == -1 or stack[top] != '{':
                ans = 0
                break
            else:
                top -= 1

    if top != -1:
        ans = 0

    print(f"#{tc} {ans}")