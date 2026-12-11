import random, subprocess, itertools
def brute(n, w, items):
    best = 0
    for mask in range(1 << n):
        tw = tv = 0
        for i in range(n):
            if mask >> i & 1:
                tw += items[i][0]; tv += items[i][1]
        if tw <= w: best = max(best, tv)
    return best
random.seed(1)
cases = []
for _ in range(300):
    n = random.randint(0, 10); w = random.randint(0, 30)
    cases.append((n, w, [(random.randint(0, 15), random.randint(0, 20)) for _ in range(n)]))
inp = str(len(cases)) + "\n" + "".join(f"{n} {w}\n" + "".join(f"{a} {b}\n" for a, b in it) for n, w, it in cases)
got = subprocess.run(["python3", "solve.py"], input=inp, capture_output=True, text=True).stdout.split()
exp = [str(brute(*c)) for c in cases]
print("mismatches:", sum(g != e for g, e in zip(got, exp)), "of", len(exp))
# timing on a large case
import time
random.seed(2)
n, w = 2000, 20000
big = f"1\n{n} {w}\n" + "".join(f"{random.randint(1,1000)} {random.randint(1,1000)}\n" for _ in range(n))
t0 = time.process_time(); r = subprocess.run(["python3", "solve.py"], input=big, capture_output=True, text=True); print("large cpu s:", round(time.process_time()-t0, 2), "out:", r.stdout.strip(), r.stderr[:200])
