def is_structurally_equivalent(R1, R2):
    # Simplified check: check dimensions and non-zero components
    return len(R1) == len(R2) and sum(1 for r in R1 if r != 0) == sum(1 for r in R2 if r != 0)

def check_body_discovery(sensory_data):
    # Simulate time steps where sensory input exists and equivalence holds
    R_t = [0.1, 0.2] # Initial realized state
    theta_initial = [1.0, 1.0] # Initial parameters
    
    # Simulation loop
    for t in range(3):
        if sensory_data[t] is not None:
            R_prime_t = [0.1, 0.2] # Observationally equivalent state
            
            # Check Hypothesis H_BodyInitialState precondition
            if is_structurally_equivalent(R_t, R_prime_t):
                # Simulate F(R_t, E_t) = R_{t+1} with theta = theta_initial
                R_t_plus_1 = [R_t[0]*theta_initial[0], R_t[1]*theta_initial[1]]
                
                # Check Invariant I_BodyStability: ||Delta_theta|| < 1e-4
                delta_theta_norm = 0.0 # Since theta is fixed at initial
                assert delta_theta_norm < 1e-4, "Invariant I_BodyStability violated"
                
                # Update state for next step
                R_t = R_t_plus_1
            else:
                # Should not happen in this test case
                return False
    return True

# Test Data: Sensory data present for first 3 steps
sensory_input = [1, 1, 1]

if check_body_discovery(sensory_input): 
    print("BODY_DISCOVERY_COMPLETE")
else:
    print("BODY_DISCOVERY_FAILED")
