import sys
sys.stdin = open('input.txt')

def Forth(t, stack):
    top = -1

    for token in t:
        if token in '+*/-': # 연산자 계산
            if top >= 1:

                i = int(stack[top])
                top -= 1
                j = int(stack[top])
                top -= 1

                if token == '+':
                    result = j + i
                if token == '-':
                    result = j - i
                if token == '*':
                    result = j * i
                if token == '/':
                    result = j / i

                top += 1
                stack[top] = result

            else:
                return 'error'

        elif token.isdigit():   # 숫자일때
            top += 1
            stack[top] = token

        else:   # '.' 일때
            if top == 0:
                return int(stack[top])
            else:
                return 'error'

    return 'error'

T = int(input())
for tc in range(1, T+1):
    t = list(map(str, input().split()))
    stack = [0] * (len(t)+1)
    print(f"#{tc} {Forth(t, stack)}")
