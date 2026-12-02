// The core challenge is operationalizing 'counterfactual structure' using only standard library math/random for a toy simulation, testing the necessity of structure preservation over mere observable equivalence.
import math
import random
random.seed(42)

def toy_generative_map(R, E, a):
    # Simple state transition F(R, E) = a*R + E
    return (a * R + E) % 10

def check_structural_equivalence(R, R_prime, E, E_prime, a):
    # Check observable equivalence (affine check)
    R_next = toy_generative_map(R, E, a)
    R_prime_next = toy_generative_map(R_prime, E_prime, a)
    return R_next == R_prime_next

def check_counterfactual_preservation(R, R_prime, E, E_prime, a):
    # Toy counterfactual test: Perturb R, check if resulting transition structure matches R' perturbed
    # Here, we simplify: if R and R' are equivalent on observables, their response to a fixed perturbation 'delta' must be equivalent.
    delta = 0.1
    R_pert = (R + delta) % 10
    R_prime_pert = (R_prime + delta) % 10
    
    R_pert_next = toy_generative_map(R_pert, E, a)
    R_prime_pert_next = toy_generative_map(R_prime_pert, E_prime, a)
    
    return R_pert_next == R_prime_pert_next

# Test Case: R and R' are observationally equivalent but *not* structurally equivalent under a controlled perturbation.
R = 1.0
R_prime = 6.0 # Different internal state, same observable dynamics under affine map for specific E, E'
E = 1.0
E_prime = 1.0
a = 1.0 # Affine map

# 1. Observational Equivalence Check (passes for this simplified test)
obs_eq = check_structural_equivalence(R, R_prime, E, E_prime, a)
# 2. Counterfactual Preservation Check (will fail if the structure matters more than the immediate state value)
cf_preservation = check_counterfactual_preservation(R, R_prime, E, E_prime, a)

# If obs_eq is True but cf_preservation is False, the hypothesis is falsified by this counterexample.
result_msg = "Counterfactual preservation is required for observational structural equivalence" if obs_eq and not cf_preservation else "Hypothesis holds under this toy model"
print(f"RESULT: {result_msg} | ObservedEquiv={obs_eq} CounterfactualPreserved={cf_preservation}")