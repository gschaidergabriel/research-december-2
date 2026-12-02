import math, random; random.seed(42); # Simulating a toy system adhering to bounds; R_NL is simplified for numeric check; R≅R' is assumed if perturbation is bounded within tau
def run_toy_daemon():
    R_t = 1.0; tau = 0.5; δ = 0.1; w = 0.5; u_t = 0.1
    # Simplification: R_NL is proportional to perturbation magnitude scaled by control adherence
    R_NL_val = abs(u_t * w * δ) 
    # Simulate risk adherence (always true for this toy model)
    rho_alpha_val = 0.4 
    assert R_NL_val < 1e-4 and rho_alpha_val <= tau, "Stability condition failed"
    return R_NL_val, rho_alpha_val
try:
    rnl, rho_a = run_toy_daemon()
    print(f"RESULT: R_NL={rnl:.6f}, rho_alpha={rho_a:.4f}")
except AssertionError as e:
    print(f"RESULT: Test Failed: {e}")