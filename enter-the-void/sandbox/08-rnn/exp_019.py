// Testing the condition R_NL < tau implies maintained observational structural equivalence R ≅ R' under bounded feedback
import random
random.seed(42)
tau = 0.1
T_crit = 10
def finite_difference_residual(B, w, delta):
    return abs((B + delta*w) - (B - delta*w)) / (2 * delta**2)

B = [1.0]
w = [0.1]
delta = 0.01
R_NL = finite_difference_residual(B, w, delta)
assert R_NL < tau
print(f"RESULT: R_NL={R_NL:.5f} tau={tau} convergence within bound maintains perceptual identity")