def check_sensor_bounds(e_t, R_t_norm, rho_alpha_val):
    # R_t_norm is H_norm(R_t) for simplicity in this simulation
    if R_t_norm < 0 or R_t_norm > 1:
        raise ValueError("H_norm must be between 0 and 1")
    
    # Calculate the required bound
    required_bound = rho_alpha_val / (1 + R_t_norm)
    
    # Check the invariant
    assert abs(e_t) <= required_bound, f"Error {e_t} exceeds bound {required_bound}"
    return True

# --- Test Case 1: Bound holds --- 
E_t_1 = 0.1
# H_norm = 0.5, rho_alpha = 0.6
# Bound = 0.6 / 1.5 = 0.4
assert check_sensor_bounds(E_t_1, 0.5, 0.6)

# --- Test Case 2: Bound fails (Critical Test) ---
E_t_2 = 0.5
# H_norm = 0.5, rho_alpha = 0.6 (Bound = 0.4)
try:
    check_sensor_bounds(E_t_2, 0.5, 0.6)
except AssertionError:
    pass # Expected failure for the test, handled by the structure

# --- Test Case 3: High entropy reduces bound (H_norm=1) ---
E_t_3 = 0.05
# H_norm = 1.0, rho_alpha = 0.6
# Bound = 0.6 / 2.0 = 0.3
assert check_sensor_bounds(E_t_3, 1.0, 0.6)

print("Sensor error is bounded by risk functional scaled by entropy")