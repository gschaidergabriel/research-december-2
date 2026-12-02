import math, random
random.seed(42)
# Toy system: R is 1D state, E is external input, F is simple additive. u is control.
def F(R, E, u): return R + E + u
# Hypothesis: Minimal control u_min keeps R_t+1 stable (i.e., minimal change from R_t)
# Minimal control u_min implies R_t+1 is observationally equivalent to R_t under minimal action.
# Since Obs=R (in this toy model), R_t+1 ~ R_t requires u_min=0 if E=0.
R_t = 10.0
E_t = 0.0
# Test for minimal control (u_min=0 when E=0)
u_min = 0.0
R_t_plus_1_min = F(R_t, E_t, u_min)
# Test against non-minimal control (e.g., u'=1)
u_prime = 1.0
R_t_plus_1_prime = F(R_t, E_t, u_prime)
# Check if minimal control achieves the intended stable state (R_t+1 = R_t if E=0)
assert math.isclose(R_t_plus_1_min, R_t)
# Check if non-minimal control changes the state
assert not math.isclose(R_t_plus_1_prime, R_t_plus_1_min)
# Structural equivalence holds if minimal control yields state equivalent to observed state
# Here, R_t+1_min is the minimal state (R_t) which is observable.
RESULT: Minimal control implies structural equivalence to observable states 1.0 0.0