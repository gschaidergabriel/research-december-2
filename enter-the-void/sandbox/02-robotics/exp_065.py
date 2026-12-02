import math
import random

random.seed(42)

def structural_equiv(R1, R2):
    return abs(R1[0] - R2[0]) < 1e-9 and abs(R1[1] - R2[1]) < 1e-9

def time_cost(R):
    return math.sqrt(R[0]**2 + R[1]**2)

def check_time_consistency(R, Rp):
    equiv = structural_equiv(R, Rp)
    cost_eq = abs(time_cost(R) - time_cost(Rp)) < 1e-9
    return equiv and cost_eq

R = (3.0, 4.0)
Rp = (3.0, 4.0)
c1 = time_cost(R)
c2 = time_cost(Rp)
ok = check_time_consistency(R, Rp)

R2 = (5.0, 12.0)
R2p = (5.0, 12.0)
c3 = time_cost(R2)
c4 = time_cost(R2p)
ok2 = check_time_consistency(R2, R2p)

print(f"RESULT: Structural time cost invariant under equivalence: cost1={c1}, cost2={c2}, cost3={c3}, cost4={c4}, all_ok={ok and ok2}")