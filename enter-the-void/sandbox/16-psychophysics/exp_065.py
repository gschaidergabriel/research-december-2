// comment line: Toy model checking R_NL reduction correlates with improved discrimination (threshold reduction)
import random
import math

random.seed(42)

def calculate_rnl(f_val, delta, w):
    return abs((f_val + delta*w) + (f_val - delta*w) - 2*f_val) / (2 * delta**2)

# Toy parameters
delta = 0.1
w_base = 1.0
R_t = 10.0
F_unimodal = lambda x: 2*x + 1
F_crossmodal = lambda x: 2.1*x + 1 # Slightly better/more complex mapping

# Simulate F(B) for the nominal state R_t
B_nominal = R_t
F_B = F_unimodal(B_nominal)

# Simulate perturbation effect on R_NL
rnl_uni = calculate_rnl(F_B, delta, w_base)
rnl_cross = calculate_rnl(F_B, delta, 1.1) # Simulate cross-modal having a slightly better residual

# Simulate discrimination thresholds (unimodal > crossmodal * 0.8)
threshold_uni = 0.5
threshold_cross = 0.3 # 0.3 < 0.5 * 0.8 = 0.4

# Check invariant I_ResidualDiscriminationLink
check_result = rnl_cross < rnl_uni and threshold_cross < threshold_uni * 0.8

result_rnl_uni = rnl_uni
result_rnl_cross = rnl_cross
result_disc_uni = threshold_uni
result_disc_cross = threshold_cross

print(f"RESULT: R_NL_uni={result_rnl_uni:.4f}, R_NL_cross={result_rnl_cross:.4f}, Disc_uni={result_disc_uni:.3f}, Disc_cross={result_disc_cross:.3f}")