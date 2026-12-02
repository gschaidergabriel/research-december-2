// Numerical test of goal decay integrity under structural equivalence and risk constraint
import math, random
random.seed(42)

# Framework symbols
# R_t: realized state (dict with goals, activation)
# M: possibility space (decay rates)
# goal_activation *= 0.85 per step, dies at < 0.1
# rho_alpha: CVaR at alpha=0.95
# tau: catastrophic bound = 0.5

def decay_activation(act, rate=0.85):
    return act * rate

def structural_equiv(R1, R2, eps=1e-3):
    # R ≅ R': isomorphism on observable goal activations
    g1 = sorted([g['act'] for g in R1['goals']])
    g2 = sorted([g['act'] for g in R2['goals']])
    return len(g1)==len(g2) and all(abs(a-b)<eps for a,b in zip(g1,g2))

def risk_functional(L_samples, alpha=0.95):
    # CVaR_alpha: mean of worst (1-alpha) tail
    L_sorted = sorted(L_samples)
    k = max(1, int((1-alpha)*len(L_sorted)))
    return sum(L_sorted[-k:]) / k

def simulate():
    # Initial state with 3 goals
    R = {'goals': [{'id':i, 'act':1.0} for i in range(3)]}
    tau = 0.5
    lambda_ = 0.1
    uncertainties = []
    
    for t in range(20):
        # Decay step
        for g in R['goals']:
            g['act'] = decay_activation(g['act'])
        # Remove dead goals
        R['goals'] = [g for g in R['goals'] if g['act'] >= 0.1]
        
        # Policy space: random perturbations to remaining goals
        Pi = []
        for _ in range(100):
            policy = {'goals': [{'id':g['id'], 'act':g['act']*random.uniform(0.9,1.1)} for g in R['goals']]}
            Pi.append(policy)
        
        # Loss samples for each policy (harm proxy: deviation from target activation 0.5)
        L_by_pi = []
        for p in Pi:
            L = [abs(g['act']-0.5) for g in p['goals']]
            L_by_pi.append(L)
        
        # Risk-constrained policy selection
        feasible = []
        for i, L in enumerate(L_by_pi):
            rho = risk_functional(L)
            if rho <= tau:
                feasible.append((i, rho, sum(L)/len(L) if L else 0))
        
        # Uncertainty: entropy over feasible policies (normalized)
        if feasible:
            probs = [1/len(feasible)] * len(feasible)
            H = -sum(p*math.log2(p) for p in probs)
            H_norm = H / math.log2(len(feasible)) if len(feasible)>1 else 0
        else:
            H_norm = 1.0  # maximum uncertainty when no feasible policy
        
        uncertainties.append(H_norm)
        
        # Check structural equivalence with reference (no decay)
        R_ref = {'goals': [{'id':i, 'act':1.0} for i in range(3)]}
        equiv = structural_equiv(R, R_ref)
        
        if not R['goals']:  # all goals dead
            break
    
    return uncertainties

unc = simulate()
avg_unc = sum(unc)/len(unc)
max_unc = max(unc)
print(f"RESULT: avg_uncertainty={avg_unc:.4f} max_uncertainty={max_unc:.4f} steps={len(unc)}")