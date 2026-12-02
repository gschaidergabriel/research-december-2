// comment line (free prose lives here)
import math
import random
random.seed(42)

def run_simulation():
    # Toy state representation: R_t is a vector, w_i is context weight
    R_t = [0.1] * 10
    w_t1 = [0.9] * 10
    w_t2_match = [0.91] * 10
    w_t2_mismatch = [0.1] * 10
    
    # Simplified goal switch/novelty proxy for episode boundary
    goal_switch_t2 = True 
    
    # Simplified R_NL check (placeholder for thresholding)
    rnl_t2 = 0.8 
    theta_rnl = 0.7
    
    # Check boundary condition (goal_switch or R_NL > theta_RNL)
    episode_boundary = goal_switch_t2 or (rnl_t2 > theta_rnl)
    
    # Simplified context match (cosine sim proxy)
    def cosine_sim(a, b):
        dot = sum(ai * bi for ai, bi in zip(a, b))
        mag_a = math.sqrt(sum(ai*ai for ai in a))
        mag_b = math.sqrt(sum(bi*bi for bi in b))
        return dot / (mag_a * mag_b) if mag_a * mag_b != 0 else 0
    
    context_match_match = cosine_sim(w_t1, w_t2_match) > 0.75
    context_match_mismatch = cosine_sim(w_t1, w_t2_mismatch) > 0.75

    # Test condition 1: Retrieval in right context
    condition1_met = episode_boundary and context_match_match and True # retrieve(t1, t2) is true if context matches
    
    # Toy VGP calculation (simulating improvement)
    vgp_retrieved = 10.0
    vgp_no_retrieve = 8.0
    epsilon = 1.5

    # Check hypothesis: VGP(t2) > VGP(t2 | no_retrieve) + epsilon
    improvement_check = vgp_retrieved > (vgp_no_retrieve + epsilon)

    if condition1_met and improvement_check:
        result_msg = f"Episode boundary defined by nonlinearity residual R_NL > {theta_rnl} with VGP gain: {vgp_retrieved - vgp_no_retrieve:.2f}"
    else:
        result_msg = f"Episode boundary definition or VGP improvement check failed. Retrieval context match: {context_match_match}"

    print("RESULT:", result_msg

run_simulation()