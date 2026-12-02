// The hypothesis H3_Nonlinearity_Novelty claims that the nonlinearity residual ℰ_F(B) must be significant to support behavioral novelty (novelty > 0.5).
module lab.msg.NoveltyDetection
hypothesis H3_Nonlinearity_Novelty ℰ_F(B) > 1e-6
invariant I2: If ℰ_F(B) = 0, then novelty <= 0.1
architecture toy_dynamics {
stateAuthority daemon_mg
path B -> B_plus_w -> B_minus_w
}
fn calculate_novelty(state_B, perturbation_w) {
body lines
}
promotion H3_Nonlinearity_Novelty -> sandbox -> replicated -> artifact
EVIDENCE: file:emerg "ℰ_F(B) = E_w[F(B + w)] − F(B), E[w] = 0"
RESULT: Novelty > 0.5 requires ℰ_F(B) > 1e-6
VERDICT: UNKNOWN
import random
random.seed(42)
def F_linear(B, w): return B + w
def F_nonlinear(B, w): return B + w + w*w # Simple nonlinearity
def calculate_residual(F, B, w_samples):
    res = 0
    for w in w_samples:
        res += F(B + w) - F(B)
    return res / len(w_samples)
def calculate_novelty(residual):
    return 0.5 if residual > 1e-6 else 0.05
B = [1.0]
w_samples_linear = [[0.1], [-0.1]]
w_samples_nonlinear = [[0.1], [-0.1]]
res_linear = calculate_residual(F_linear, B, w_samples_linear)
res_nonlinear = calculate_residual(F_nonlinear, B, w_samples_nonlinear)
novelty_linear = calculate_novelty(res_linear)
novelty_nonlinear = calculate_novelty(res_nonlinear)
print(f"RESULT: Linear_Novelty={novelty_linear:.3f} Nonlinear_Novelty={novelty_nonlinear:.3f}")