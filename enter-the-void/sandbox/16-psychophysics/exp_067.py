// Perception-Memory-Risk tradeoff: test policy selection under risk constraint tau when goal activation decays below 0.1
module lab.msg.PerceptionMemoryRiskTradeoff
hypothesis H_ObsMemoryRiskTradeoff: FOR ALL t, (R_t ≅ R'_t AND E_t ∈ M AND goal_activation(t) < 0.1) IMPLIES (pi* = argmin_{pi in Pi, rho_alpha(L|P_pi)<=tau} [ E_pi[L] + 0.1 * rho_alpha(L|P_pi) ])
invariant I_RiskPolicySelection: fn check_policy_selection(R_t, E_t, u_t) { return rho_alpha(L|P_pi) <= tau }
architecture DaemonStateProcessor { stateAuthority CoreDecisionEngine; path Obs -> MemoryBuffer -> RiskEvaluator }
fn execute_decision(obs_e, memory_z, risk_e) { body lines }
promotion lab.msg.PerceptionMemoryRiskTradeoff -> sandbox -> replicated -> artifact
EVIDENCE: grf "pi* = argmin_{pi in Pi, rho_alpha(L|P_pi)<=tau} [ E_pi[L] + lambda * rho_alpha(L|P_pi) ]"

import math, random

random.seed(42)

# Parameters
tau = 0.5
lam = 0.1
alpha = 0.95
K = 1000  # samples per policy
policies = ["safe", "medium", "risky"]
goal_act = 1.0
decay = 0.85

# Loss distributions per policy (mean, std)
loss_params = {
    "safe":   (0.10, 0.02),
    "medium": (0.30, 0.10),
    "risky":  (0.60, 0.30)
}

def sample_loss(mu, sigma, n):
    return [max(0.0, random.gauss(mu, sigma)) for _ in range(n)]

def cvar(samples, alpha):
    s = sorted(samples)
    k = max(1, int(math.ceil((1 - alpha) * len(s))))
    return sum(s[-k:]) / k

def eval_policy(name):
    mu, sig = loss_params[name]
    L = sample_loss(mu, sig, K)
    E = sum(L) / K
    CV = cvar(L, alpha)
    return E, CV, L

# Simulate goal decay over cycles until < 0.1
cycle = 0
while goal_act >= 0.1 and cycle < 50:
    goal_act *= decay
    cycle += 1

# Evaluate policies
results = {}
for p in policies:
    E, CV, L = eval_policy(p)
    results[p] = (E, CV, L)
    print(f"Cycle {cycle}: {p} E={E:.4f} CVaR={CV:.4f} goal_act={goal_act:.4f}")

# Select pi*: feasible (CVaR <= tau) minimizing E + lam * CVaR
feasible = {p: (E, CV) for p, (E, CV, _) in results.items() if CV <= tau}
if not feasible:
    pi = "none"
else:
    pi = min(feasible, key=lambda p: feasible[p][0] + lam * feasible[p][1])

E_pi, CV_pi = feasible.get(pi, (0,0))
print(f"RESULT: pi*={pi} goal_act={goal_act:.4f} CVaR={CV_pi:.4f} E+lam*CVaR={E_pi + lam*CV_pi:.4f} feasible={list(feasible.keys())}")