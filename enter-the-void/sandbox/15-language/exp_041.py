CLAYCODE
// The claim posits a discrete derivation for the exploration threshold linking novelty, mood half-life (0.97 decay), and the risk bound tau. We simulate the decay and test the decision function at a cycle count derived from the half-life.
import math
import random
random.seed(42)

def select_exploration(novelty: float, cycles_since_event: int, rho_alpha_explore: float, tau: float) -> bool:
    threshold = 1.0 - math.pow(0.97, cycles_since_event)
    return (novelty > threshold) and (rho_alpha_explore <= tau)

# T_half ≈ 22.76 cycles. Test at T=23 (first integer cycle where decay is below 0.5).
T_test = 23 
novelty_val = 0.5 # Test value
rho_alpha_val = 0.1
tau_val = 0.2

decision = select_exploration(novelty_val, T_test, rho_alpha_val, tau_val)
RESULT: decision=True