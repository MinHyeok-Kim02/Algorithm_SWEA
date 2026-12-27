import sys; sys.stdin = open('input.txt')

T = int(input())
for tc in range(1, T+1):
    s = input().strip()
    result = f"#{tc}"
    for i in range(0, len(s), 7):
        chunk = s[i:i + 7]
        num = int(chunk, 2)
        result += " " + str(num)
    print(result)