import random
import math

random.seed(42)

# Toy states R and R' that are observationally equivalent (R ≅ R')
# Represented by simple deterministic functions/mappings
def f_R(input_val): return 2 * input_val + 1
def f_R_prime(input_val): return 2 * input_val + 1 # Same mapping/structure

# Intervention I: apply +1 to input
def apply_intervention(f, input_val):
    return f(input_val + 1)

# Test setup: Input 5
input_val = 5
# Counterfactual prediction: For R ≅ R', the effect of intervention I should be identical on both states.
# Delta Y = E[Y | do(I=1)] - E[Y | do(I=0)] -> 0 if structure is preserved under intervention
y_R_do_I = apply_intervention(f_R, input_val) - f_R(input_val)
y_R_prime_do_I = apply_intervention(f_R_prime, input_val) - f_R_prime(input_val)

# Fidelity check: Measures if the predicted change (Delta Y) is structurally preserved (i.e., the difference in effects is zero)
fidelity = abs(y_R_do_I - y_R_prime_do_I) < 1e-9

# Since f_R and f_R_prime are identical functions preserving structure, fidelity must hold.
result_fidelity = 1.0 if fidelity else 0.0

RESULT: Counterfactual prediction fidelity: 1.0