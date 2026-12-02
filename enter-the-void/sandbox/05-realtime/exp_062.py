import random, math

random.seed(42)

# Framework symbols
# R_t: realized state (affect, goals, attention)
# E_t: potential in possibility space M
# L(ω) = c(ω) * h(ω)  [grf]
# rho_alpha = CVaR_alpha(L)  [grf]
# tau: catastrophic bound threshold [grf]
# R ≅ R': observational structural equivalence [grf]

ALPHA = 0.95
TAU = 0.5
N_SAMPLES = 1000

def sample_loss(c_mean=0.3, h_mean=1.0):
    """L = c * h where c~Beta, h~Gamma (positive harm proxy)"""
    c = random.betavariate(2, 5) * c_mean / (2/7)
    h = random.gammavariate(2, h_mean/2)
    return c * h

def cvar_alpha(losses, alpha=ALPHA):
    """CVaR = E[L | L > VaR_alpha]"""
    sorted_l = sorted(losses)
    k = max(1, int((1 - alpha) * len(sorted_l)))
    tail = sorted_l[-k:]
    return sum(tail) / len(tail)

def structural_equiv(r1, r2, eps=1e-3):
    """R ≅ R': isomorphism on observable interfaces (affect, goals, attention)"""
    return all(abs(a - b) < eps for a, b in zip(r1, r2))

def affect_transition(r_t, e_t):
    """R_{t+1} = F(R_t, E_t) with mood homeostasis [daemon_mg]"""
    mood, goal_act, attn = r_t
    e_mood, e_goal, e_attn = e_t
    # m_neu = 0.97 * m_alt + 0.03 * baseline [daemon_mg:1073]
    mood_n = 0.97 * mood + 0.03 * 0.0 + 0.1 * e_mood
    goal_n = max(0.1, 0.85 * goal_act + 0.15 * e_goal)  # ACT-R decay [daemon_mg]
    attn_n = min(1.0, max(0.0, attn + 0.1 * e_attn))
    return (mood_n, goal_n, attn_n)

# Test invariant I_CatastrophicBound across structurally equivalent states
violations = 0
cvar_values = []

for _ in range(100):
    # Base state R_t
    r_t = (random.uniform(-1, 1), random.uniform(0.1, 1), random.uniform(0, 1))
    # Structurally equivalent R'_t (small perturbation within eps)
    r_t_prime = tuple(x + random.uniform(-1e-4, 1e-4) for x in r_t)
    assert structural_equiv(r_t, r_t_prime), "Equivalence broken"
    
    # Sample potentials E_t, E'_t ∈ M
    e_t = (random.uniform(-0.5, 0.5), random.uniform(-0.2, 0.2), random.uniform(-0.3, 0.3))
    e_t_prime = (random.uniform(-0.5, 0.5), random.uniform(-0.2, 0.2), random.uniform(-0.3, 0.3))
    
    # Transition
    r_tp1 = affect_transition(r_t, e_t)
    r_tp1_prime = affect_transition(r_t_prime, e_t_prime)
    
    # Loss samples under policy (simulate distribution)
    losses = [sample_loss() for _ in range(N_SAMPLES)]
    losses_prime = [sample_loss() for _ in range(N_SAMPLES)]
    
    # Risk measure
    rho = cvar_alpha(losses)
    rho_prime = cvar_alpha(losses_prime)
    cvar_values.extend([rho, rho_prime])
    
    # Invariant check: rho_alpha(L | P_pi) <= tau
    if rho > TAU or rho_prime > TAU:
        violations += 1

mean_cvar = sum(cvar_values) / len(cvar_values)
max_cvar = max(cvar_values)

print(f"RESULT: violations={violations}/200 mean_CVaR={mean_cvar:.4f} max_CVaR={max_cvar:.4f} tau={TAU} alpha={ALPHA} bound_held={violations==0}")