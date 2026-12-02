import random
import math

random.seed(42)

# Toy state representations R and R' differing internally but equivalent externally
# We simulate structural equivalence R ≅ R' via an external check function
def is_observationally_equivalent(R, R_prime):
    # Simplified: check if observable parts match (e.g., position, velocity)
    return R['pos'] == R_prime['pos'] and R['vel'] == R_prime['vel']

# Toy time cost function (should only depend on observable factors)
def calculate_time_cost(R):
    # Cost proportional to magnitude of observed movement (distance moved)
    return math.sqrt(R['pos'][0]**2 + R['pos'][1]**2)

# Test setup
R1 = {'pos': (1.0, 2.0), 'vel': (0.1, 0.2), 'internal_h': 99}
R2 = {'pos': (1.0, 2.0), 'vel': (0.1, 0.2), 'internal_h': 100} # Different internal state
R3 = {'pos': (1.1, 2.1), 'vel': (0.1, 0.2), 'internal_h': 99} # Different observable state

# Check hypothesis H_StructuralTime
eq12 = is_observationally_equivalent(R1, R2)
cost1 = calculate_time_cost(R1)
cost2 = calculate_time_cost(R2)
eq13 = is_observationally_equivalent(R1, R3)

assert eq12 == True
assert cost1 == cost2
assert eq13 == False

RESULT: Structural time cost must be invariant under observational equivalence: cost1=2.23606797749979, cost2=2.23606797749979