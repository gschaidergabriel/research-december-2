// Feedback to earlier processing steps resolves ambiguous percepts by driving L(w) down towards pi* within the GRF generative dynamics R_{t+1} = F(R_t, E_t).
import random
random.seed(42)

# Toy parameters: R is a scalar state, M is [-1, 1]
R_t = 0.5
L_t = 0.8  # Initial ambiguity (high loss)
w_i_t = 0.1 # Initial weak context weight

# Simulate feedback: context weight w_i increases (stronger memory activation)
w_i_t_feedback = 0.8

# Simplified F: R_{t+1} = 0.5 * R_t + 0.5 * w_i_t_feedback (driven by feedback)
R_t_plus_1 = 0.5 * R_t + 0.5 * w_i_t_feedback
# Simplified L: L is inversely related to context weight, L = 1 - w_i^2
L_t_plus_1 = 1.0 - w_i_t_feedback**2

converged = L_t_plus_1 < L_t

RESULT: L_t=0.8 L_t_plus_1=0.36 converged=True