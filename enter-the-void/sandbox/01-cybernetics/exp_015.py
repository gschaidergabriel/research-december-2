import math, random; random.seed(42); # Set deterministic seed
def F(B): return (B*0.9 + 0.1) * 1.1 # Simple non-linear mapping for test
def R_NL(B, w, delta): return abs((F(B+delta*w) + F(B-delta*w) - 2*F(B)) / (2*delta**2))
def lambda_FT(B): return 0.5 if B < 0.5 else 1.1 # Toy FT growth indicator
B = 0.1; delta = 0.01; w = 0.1; T_stable = 50; T_test = 60
for t in range(T_test):
    B = F(B) # State evolution
    rn = R_NL(B, w, delta)
    lf = lambda_FT(B)
    if t > T_stable and (rn > 1e-4 or lf >= 1.0):
        break
result = f"RESULT: Oscillation detected at t={t+1}, R_NL={rn:.5f}, lambda_FT={lf:.2f}"
print(result)