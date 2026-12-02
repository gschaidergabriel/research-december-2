import math, random
random.seed(42)
def F(R, E, u): return (R + E + u) % 10 # Simple linear dynamics R_{t+1} = F(R_t, E_t, u_t)
def H_norm(R): return abs(R % 2 - 1) / 2.0 # Toy normalized entropy (0 to 1)
tau = 10
R_0 = 5
E_const = 1
u_dist = 3
T_max = 5 * tau
R_t = R_0
t = 0
while t < T_max and H_norm(R_t) >= 0.05:
    R_t = F(R_t, E_const, u_dist)
    t += 1
if H_norm(R_t) < 0.05:
    T_comp = t
else:
    T_comp = T_max + 1
print(f"RESULT: Compensation time T_comp = {T_comp}")