import sys; sys.stdin = open('input.txt')

def solve(n, k):
    memo = {}

    def dfs(mask):
        if mask in memo:
            return memo[mask]

        remain = [i for i in range(n) if mask >> i & 1]

        if len(remain) == 1:
            memo[mask] = k[remain[0]]
            return memo[mask]

        best = 0
        last = len(remain) - 1
        for p, i in enumerate(remain):
            if p == 0:
                gain = k[remain[p + 1]]
            elif p == last:
                gain = k[remain[p - 1]]
            else:
                gain = k[remain[p - 1]] * k[remain[p + 1]]

            best = max(best, gain + dfs(mask ^ (1 << i)))

        memo[mask] = best
        return best

    return dfs((1 << n) - 1)

T = int(input())
for tc in range(1, T + 1):
    n = int(input())
    k = list(map(int, input().split()))
    print("#{} {}".format(tc, solve(n, k)))