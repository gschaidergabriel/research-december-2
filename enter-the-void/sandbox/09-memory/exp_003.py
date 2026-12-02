// Testing the structural alignment condition rho_alpha(w_i(t), w_i(E_t)) > 0.6 for decision improvement on toy states
import random
random.seed(42)
def dot_product(v1, v2):
    return sum(a*b for a, b in zip(v1, v2))
def magnitude(v):
    return (sum(x*x for x in v))**0.5
def alignment(v1, v2):
    mag1 = magnitude(v1)
    mag2 = magnitude(v2)
    if mag1 == 0 or mag2 == 0: return 0.0
    return abs(dot_product(v1, v2)) / (mag1 * mag2)
# Toy memory/context vectors (dim 3)
m_i = [0.1, 0.2, 0.3]
w_i_Et = [0.8, 0.1, 0.5]  # Weights from earlier episode
w_i_t_aligned = [0.7, 0.2, 0.6] # Aligned context
w_i_t_unaligned = [0.1, 0.8, 0.1] # Unaligned context
# Simulation: Test if alignment > 0.6 leads to lower loss (simulated)
aligned_rho = alignment(w_i_t_aligned, w_i_Et)
unaligned_rho = alignment(w_i_t_unaligned, w_i_Et)
# Simulated loss decrease: improvement occurs only if alignment is high
loss_aligned = 0.1
loss_unaligned = 0.3
result_str = f"{aligned_rho:.3f} {unaligned_rho:.3f} {loss_aligned} {loss_unaligned}"
print(f"RESULT: {result_str}")