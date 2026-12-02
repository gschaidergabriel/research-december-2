import math
import random

random.seed(42)

def F(x):
    return 0.5 * x * x + 0.1 * math.sin(x) + 0.05 * x**3

def rnl(B, w, delta):
    return abs((F(B + delta * w) + F(B - delta * w) - 2 * F(B)) / (2 * delta * delta))

max_rnl = 0.0
violations = 0
total = 0

for _ in range(1000):
    B = random.uniform(-2.0, 2.0)
    w = random.uniform(-1.0, 1.0)
    delta = random.uniform(0.01, 0.1)
    val = rnl(B, w, delta)
    max_rnl = max(max_rnl, val)
    if val >= 0.02:
        violations += 1
    total += 1

print(f"RESULT: max_R_NL={max_rnl:.6f} violations={violations}/{total} threshold=0.02 bounded={violations==0}")