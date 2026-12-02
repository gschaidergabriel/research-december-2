import random
import math

random.seed(42)

def calculate_h_norm(state_size=10):
    # Toy H_norm calculation: assume uniform distribution over K=state_size states
    h = math.log2(state_size)
    return h / math.log2(state_size) # H_norm = 1 for uniform

def calculate_rnl(R_t, w, delta):
    # Toy R_NL calculation: use a simple quadratic residual proxy
    # R_NL is ‖[F(R_t+d) + F(R_t-d) - 2F(R_t)] / (2d^2)‖
    # Simulate a small, bounded residual based on inputs
    return abs(w * delta * 0.05)

def is_observationally_equivalent(R_t, R_prime_t):
    # Toy check: structural equivalence holds if state vectors are close (within threshold 0.1)
    return sum((a - b)**2 for a, b in zip(R_t, R_prime_t)) < 0.1

# Setup parameters
R_t = [0.1, 0.2]
R_prime_t = [0.11, 0.21]
w = 0.5
delta = 0.1
h_norm = calculate_h_norm()
rnl_val = calculate_rnl(R_t, w, delta)

# Check invariant I_BodyCheck
if is_observationally_equivalent(R_t, R_prime_t):
    condition_met = rnl_val < (1/10 * h_norm)
else:
    condition_met = True # Vacuously true if R_t is not equivalent to R'_t

# Final check logic (mimicking the original intent without invalid Python syntax)
if is_observationally_equivalent(R_t, R_prime_t) and not condition_met:
    final_result = "FAILURE"
elif is_observationally_equivalent(R_t, R_prime_t) and condition_met:
    final_result = "SUCCESS"
else:
    final_result = "VACUOUSLY_TRUE"

print(f"RESULT: {final_result} R_NL={rnl_val:.4f} H_norm={h_norm:.4f}")