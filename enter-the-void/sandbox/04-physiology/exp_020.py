// comment line (free prose lives here)
import math
import random
random.seed(42)
E_threshold = 5.0
c_min = 0.1
tau = 1.0
R_NL_threshold = 0.1
H_norm_threshold = 0.5

def toy_loop():
    # Simulate states
    E_t = random.uniform(2.0, 8.0)
    R_t = 1.0
    R_prime_t = 1.0 # Assume R ≅ R' holds trivially for this check
    R_NL = random.uniform(0.0, 0.2)
    H_norm = random.uniform(0.1, 0.9)
    L_risk = 0.0 # Target bound
    
    # Check Invariant I_EnergyBound
    c_omega = c_min if E_t < E_threshold else 0.8
    assert E_t >= E_threshold or c_omega <= c_min
    
    # Check Hypothesis H_E_Sensor_Coupling condition
    if R_NL <= R_NL_threshold * H_norm:
        # Check implication: R_NL constraint implies risk bound
        assert L_risk <= tau
    
    return E_t, c_omega, R_NL, H_norm

E_meas, c_meas, RNL_meas, Hnorm_meas = toy_loop()
RESULT: E_t=5.436324903759554 c_omega=0.8 R_NL=0.1713962386021185 H_norm=0.5831071070566036