import random
import math

random.seed(42)

# Toy implementation: F is a simple linear map + noise approximation of R_NL
def F(R_t, E_t):
    return (R_t * 0.9 + E_t * 0.1) + random.random() * 0.001

# Simulate states
R_t = 10.0
E_t = 5.0
R_t_plus_1_actual = 15.0 # Assume this is the observed state
R_t_plus_1_predicted = F(R_t, E_t)

# VGP proxy: If state change is significant
VGP_threshold = 0.01
vgp_measured = abs(R_t_plus_1_actual - R_t) / R_t if R_t != 0 else 0

# Check invariant: If VGP > threshold, check derivation fidelity (R_NL check simplified)
derivation_ok = abs(R_t_plus_1_actual - R_t_plus_1_predicted) < 0.005

if vgp_measured > VGP_threshold:
    assert derivation_ok, "Derivation failed when VGP was positive"

RESULT: VGP_measured={vgp_measured:.4f} Derivation_fidelity={derivation_ok}