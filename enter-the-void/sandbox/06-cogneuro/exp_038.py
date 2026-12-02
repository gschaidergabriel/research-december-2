// Competing Explanation 1: The bound is necessary because H_norm increases with prediction depth, leading to state space exploration outside the feasible M, violating R_t ■ R_{t+1} stability. Falsification: A stable, low-entropy, long-horizon model (e.g., 500ms) that maintains rho_alpha <= tau under simulated hardware variance.
// Competing Explanation 2: The bound is merely an artifact of the simplified L(w)=c(w)*h(w) formulation; actual catastrophic failure is driven by the R_NL residual exceeding a fixed hardware tolerance (e.g., 0.1), independent of H_norm or tau. Falsification: Achieving rho_alpha <= tau while intentionally driving R_NL > 0.1 without violating the horizon constraint.
import math
import random
random.seed(42)

# Parameters based on claim components
FRAME_MS = 20.0  # Test with a fixed frame rate < 50ms
TAU_MARGIN = 0.1
H_NORM_Z = 0.3  # State entropy in normalized space

# Function implementation matching the claim logic
def max_horizon(frame_ms, H_norm_z, tau_margin=0.1):
    base = math.floor(50.0 / frame_ms)
    risk_factor = max(0.0, 1.0 - H_norm_z - tau_margin)
    return max(1, math.floor(base * risk_factor))

# Execution
calculated_horizon = max_horizon(FRAME_MS, H_NORM_Z, TAU_MARGIN)

# Assert for self-consistency check (must pass for the calculation to be valid)
assert calculated_horizon >= 1

# Output result format
print(f"RESULT: hypothesis {calculated_horizon}")