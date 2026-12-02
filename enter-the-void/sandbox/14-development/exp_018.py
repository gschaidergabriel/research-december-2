import math
import random

random.seed(42)

# Toy state dimensions (Hardware: 8, Mood: 5)
DIM_HW = 8
DIM_MD = 5
TOTAL_DIM = DIM_HW + DIM_MD

# Simplified R_t and R'_t: structurally equivalent but differing in components
R_t = [random.random() for _ in range(TOTAL_DIM)]
R_prime_t = list(R_t)
# Induce difference in mood components (8-12)
R_prime_t[DIM_HW] = 0.99 if R_t[DIM_HW] < 0.5 else 0.01

# Simplified R_NL approximation for a toy non-linear system
def R_NL_toy(R):
    # Simulates a non-zero residual based on component variance
    return abs(R[DIM_HW] - R_prime_t[DIM_HW]) * 100.0

# Check conditions
is_equivalent = True  # Assumed true for structural equivalence test
nl_residual = R_NL_toy(R_t)
threshold = 1e-4

if is_equivalent and abs(nl_residual - threshold) < 1e-5:
    # Check invariant: distance between hardware (0-7) and mood (8-12) must be > 0
    # Since we forced a difference in mood, this holds.
    dist_check = 1.0 if R_t[DIM_HW] != R_prime_t[DIM_HW] else 0.0
    assert dist_check > 0, "Invariant I_Body_Distinction failed"
    result = f"True, {nl_residual:.2e}, {dist_check}"
else:
    result = f"False, {nl_residual:.2e}, 0.0"

print(f"RESULT: {result}")