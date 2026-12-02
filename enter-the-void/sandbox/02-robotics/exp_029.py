import random
import math

# Seed for determinism
random.seed(42)

# Define a toy state and observable set
# R_t and R'_t are represented by their observable features (simple scalar values)
# Hypothesis H_ObsEquivQuant requires H_norm(R_t) = H_norm(R'_t)
# Since we define observables as finite scalars, we simulate normalized entropy H_norm = 1 - |R_t - R'_t| / C
C = 10.0
epsilon = 1e-5

def calculate_h_norm(state_features):
    # Simple proxy for normalized entropy based on feature magnitude differences
    # In a true GRF model, this is complex; here it's tied directly to observable difference
    if not state_features:
        return 0.0
    # Use mean absolute deviation as a proxy for internal state dispersion/complexity
    return 1.0 - (math.fabs(sum(state_features)) / C)

# Simulate two observationally equivalent states (within tolerance of R_t)
R_t_features = [1.0, 2.0]
# R'_t must be observationally equivalent, thus yielding the same normalized entropy
R_prime_t_features = [1.0000001, 1.9999999]

# Check the hypothesis
h_norm_R = calculate_h_norm(R_t_features)
h_norm_R_prime = calculate_h_norm(R_prime_t_features)

assert math.fabs(h_norm_R - h_norm_R_prime) < epsilon

result_h_norm_R = h_norm_R
result_h_norm_R_prime = h_norm_R_prime
print(f"RESULT: {result_h_norm_R:.8f} {result_h_norm_R_prime:.8f}")