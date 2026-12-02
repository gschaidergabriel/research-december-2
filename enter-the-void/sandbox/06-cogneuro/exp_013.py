// The claim attempts to link entropy stabilization (a dynamic property) directly to observational structural equivalence (a static, interface-dependent isomorphism R ≅ R'). This conflation is mathematically weak because R ≅ R' only constrains *observable* features, not the internal trajectory dynamics (like entropy change) driven by F.
import random
random.seed(42)
def calculate_entropy(p):
    if sum(p) == 0: return 0.0
    return -sum(pi * (math.log2(pi) if pi > 0 else 0) for pi in p)

import math
def check_entropy_dynamics():
    # Simulate a system state R_t with high entropy
    R_t_probs = [0.25, 0.25, 0.25, 0.25]
    H_t = calculate_entropy(R_t_probs)
    # Simulate a successor state R_{t+1} under zero input u(t)=0
    # We test the NON-equivalent case (NOT R_t ≅ R_{t+1})
    # For the claim to hold, H_{t+1} must strictly decrease if non-equivalent.
    R_t_plus_1_probs = [0.3, 0.2, 0.2, 0.3] # Different distribution, non-equivalent
    H_t_plus_1 = calculate_entropy(R_t_plus_1_probs)
    threshold = 0.25 - 1e-4
    assert H_t_plus_1 <= threshold, "Fails invariant: H must decrease if not equivalent"
    return H_t_plus_1, H_t

H_next, H_current = check_entropy_dynamics()
print(f"RESULT: {H_next} <= {H_current} - 1e-4")