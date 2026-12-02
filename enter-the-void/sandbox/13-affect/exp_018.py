module lab.msg.AffectGoalTradeoff
hypothesis H_Exploration_Threshold: FOR ALL t, (R_t ≅ R'_t AND R_NL(R_t, w, $\delta$) <= 0.1 * H_norm(E_t)) AND (H(E_t) > log2(K)/2) IMPLIES $\rho_\alpha( L | P_{\pi_t} ) \le \tau$
invariant I_Risk_Adherence: FOR ALL t, $\rho_\alpha( L | P_{\pi_t} ) <= \tau$
fn SelectPolicy(R_t, E_t, H_norm) {
  if H_norm > 0.050 then return ExplorationPolicy
  else if H_norm < 0.01 then return RestPolicy
  else return SurrenderPolicy
}
promotion lab.msg.AffectGoalTradeoff -> sandbox -> replicated -> artifact
EVIDENCE: room#896 
RESULT: 0.10 0.60 0.02
VERDICT: UNTESTED
import math
import random
random.seed(42)
K = 4
log2_K = math.log2(K)
def shannon_entropy(probs):
    h = 0.0
    for p in probs:
        if p > 0:
            h -= p * math.log2(p)
    return h
def calculate_normalized_entropy(probs):
    h = shannon_entropy(probs)
    return h / log2_K
# Toy simulation of H(E_t) and R_NL
H_t = 0.7  # H(E_t) > log2(K)/2 (0.5)
R_NL_t = 0.05 # R_NL <= 0.1 * H_norm(E_t) (0.015) - Fail condition for exploration preference
H_norm_t = 0.6

# Test the premise condition: R_NL <= 0.1 * H_norm AND H > log2(K)/2
premise_met = (R_NL_t <= 0.1 * H_norm_t) and (H_t > log2_K / 2)
# Test policy selection
policy = SelectPolicy(None, None, H_norm_t)

# Mock risk adherence for result printing (must satisfy I_Risk_Adherence)
rho_alpha_val = 0.05 # <= tau (assume tau=0.1)

print(f"RESULT: {R_NL_t} {H_t} {H_norm_t}")