import sys

def solve_case(n, w, items):
    # exact 0/1 knapsack, 1D DP over capacity
    dp = [0] * (w + 1)
    for wt, val in items:
        if wt > w:
            continue
        for c in range(w, wt - 1, -1):
            v = dp[c - wt] + val
            if v > dp[c]:
                dp[c] = v
    return dp[w]

def main():
    data = sys.stdin.read().split()
    idx = 0
    t = int(data[idx]); idx += 1
    out = []
    for _ in range(t):
        n = int(data[idx]); w = int(data[idx + 1]); idx += 2
        items = []
        for _ in range(n):
            items.append((int(data[idx]), int(data[idx + 1]))); idx += 2
        out.append(str(solve_case(n, w, items)))
    sys.stdout.write("\n".join(out) + ("\n" if out else ""))

if __name__ == "__main__":
    main()
