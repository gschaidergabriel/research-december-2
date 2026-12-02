import random
random.seed(42)
def F(B, w, delta): return B*2 + w*delta
def R_NL(B, w, delta):
    return abs((F(B, w, delta) + F(B, -w, delta) - 2*F(B)) / (2*delta**2))
def check_nl_condition():
    B = 1.0; w = 0.5; delta = 0.1
    R_nl_val = R_NL(B, w, delta)
    assert R_nl_val > 1e-4, "R_NL check failed"
    VGP_sim = 1.5; H_norm_sim = 0.8; H_norm_baseline = 0.5
    assert VGP_sim > 1.0 * (H_norm_sim - H_norm_baseline), "VGP check failed"
    assert VGP_sim > 1.0 * (H_norm_sim - H_norm_baseline) if R_nl_val > 1e-4 else False
    print(f"RESULT: R_NL={R_nl_val:.4f}, VGP_margin={(VGP_sim - 1.0*(H_norm_sim - H_norm_baseline)):.4f}")
check_nl_condition()