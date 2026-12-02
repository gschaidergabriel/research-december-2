import random
import math

random.seed(42)

# Toy parameters for 1D state, simple F(R, E, u) = 0.5*R + 0.1*E + 0.2*u
def F(R, E, u):
    return 0.5 * R + 0.1 * E + 0.2 * u

# Toy Non-linearity residual approximation for testing I_Feedback_Convergence
def E_F(B, w):
    # Simplified: measures deviation from affine behavior
    return abs(0.1) * (1.0 - abs(w))

# Initial state and values
R_amb = 1.0
R_true = 2.0
E_amb = 0.5
w_initial = 0.5
threshold = 0.01
cycles = 2

# Cycle 1: No feedback (initial state)
E_F_0 = E_F(R_amb, w_initial)
w_1 = w_initial

# Cycle 2: With feedback (u_feedback drives w towards 0.1)
w_2 = 0.1
E_F_2 = E_F(R_amb, w_2)

# Check invariant I_Feedback_Convergence
is_converged = E_F_2 < threshold

# Result calculation
convergence_status = "Converged" if is_converged else "Failed"
result_str = f"RESULT: {convergence_status}, E_F_2={E_F_2:.4f}"
print(result_str)