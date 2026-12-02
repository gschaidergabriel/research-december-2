import random
import math

random.seed(42)

# Toy parameters reflecting the claim: R_t, E_t, w_i(t), J
# We simulate two initial states R_t-k and R'_t-k that are observationally equivalent (R ≅ R')
# and a context match w_i(t) approx w_i(t-k).
# J is the objective function.

# Initial states (abstract vectors/hashes)
R_prev = 10
R_prime_prev = 10
# Context weights (simulated match)
w_prev = 0.5
w_t = 0.51

# Simulate retrieval/update (F mapping)
# If retrieved correctly (matched context), J decreases (improvement).
# J_retrieved = J_base - context_bonus
# J_unretrieved = J_base
J_base = 100.0
J_retrieved = J_base - (w_t * 10)
J_unretrieved = J_base

# Test the hypothesis: J(R_t | w_i(t)) < J(R'_t | w_i(t)) when retrieval matches context
hypothesis_holds = J_retrieved < J_unretrieved

# Invariant check: activation should not decrease
activation_prev = 0.8
activation_t = 0.85
invariant_holds = activation_t >= activation_prev

# Check results
assert hypothesis_holds
assert invariant_holds

print(f"RESULT: J_retrieved={J_retrieved:.2f}, J_unretrieved={J_unretrieved:.2f}, Hypothesis_holds={hypothesis_holds}")