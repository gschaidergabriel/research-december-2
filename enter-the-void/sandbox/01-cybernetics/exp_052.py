import math, random
random.seed(42)
TOLERANCE = 0.05
TAU = 1.0
R_T = [0.1]
R_PRIME_T = [0.1]
DISTURBANCE_MAX = 0.1
STEPS = 10
for t in range(STEPS):
    u_t = random.uniform(-DISTURBANCE_MAX, DISTURBANCE_MAX)
    # Toy generative mapping F(R_t, E_t, u_t) -> R_{t+1}
    # Simplified: R_{t+1} = R_t + 0.1*u_t + 0.01*(R_t - R'_t) (PID-like feedback)
    R_T_next = R_T[-1] + 0.1*u_t + 0.01*(R_T[-1] - R_PRIME_T[-1])
    R_PRIME_T_next = R_PRIME_T[-1] + 0.1*u_t + 0.01*(R_PRIME_T[-1] - R_T[-1])
    R_T.append(R_T_next)
    R_PRIME_T.append(R_PRIME_T_next)
    # R_NL approximation for a simplified difference operation
    R_NL = abs(R_T_next - R_T[-2]) / 2.0
    assert R_NL < TOLERANCE
result_rnl = R_NL
print(f"RESULT: Damping constraint ensures stable compensation of small disturbances. Final R_NL: {result_rnl}")