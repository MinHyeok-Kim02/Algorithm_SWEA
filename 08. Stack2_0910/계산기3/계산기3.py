import sys
sys.stdin = open('input.txt')

T = int(input())
for tc in range(1, T+1):
    N = int(input())
    fx = input()
    susik = ''

    stack = [0]*100
    top = -1
    icp = {'(':3, '*':2, '/':2, '+':1, '-':1}
    isp = {'(':0, '*':2, '/':2, '+':1, '-':1}

    for x in fx:
        if x not in '(+-*/)':   # 피연산자
            susik += x
        elif x == ')':      # '('까지 pop()
            while stack[top] != '(':    # peek
                susik += stack[top]
                top -= 1
            top -= 1        # '(' 버림. pop
        else:   # '(+-*/'
            if top==-1 or isp[stack[top]] < icp[x]: # 토큰의 우선순위가 더 높으면
                top += 1    # push
                stack[top] = x
            elif isp[stack[top]] >= icp[x]:
                while top > -1 and isp[stack[top]] >= icp[x]:
                    susik += stack[top]
                    top -= 1
                top += 1  # push
                stack[top] = x

    while top > -1:  # 남은 연산자 flush
        susik += stack[top]
        top -= 1

    top = -1  # 계산용으로 재사용하기 전 초기화

    for x in susik:
        if x not in '+-/*':  # 피연산자면...
            top += 1  # push(x)
            stack[top] = int(x)
        else:
            op2 = stack[top]  # pop()
            top -= 1
            op1 = stack[top]  # pop()
            top -= 1
            if x == '+':  # op1 + op2
                top += 1  # push()
                stack[top] = op1 + op2
            elif x == '-':
                top += 1
                stack[top] = op1 - op2
            elif x == '/':
                top += 1
                stack[top] = op1 / op2
            elif x == '*':
                top += 1
                stack[top] = op1 * op2

    print(f"#{tc} {stack[top]}")

