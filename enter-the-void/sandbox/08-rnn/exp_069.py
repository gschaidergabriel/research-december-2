import math, random
random.seed(42)

def entropy(p):
    return -sum(x * math.log2(x) for x in p if x > 0)

def h_norm(p):
    return entropy(p) / math.log2(len(p))

def te_feedback_to_early(prev_early, curr_early, feedback):
    # Simplified TE: mutual information between feedback and early change
    joint = {}
    for f, pe, ce in zip(feedback, prev_early, curr_early):
        key = (f, pe, ce)
        joint[key] = joint.get(key, 0) + 1
    n = len(feedback)
    te = 0.0
    for (f, pe, ce), cnt in joint.items():
        p = cnt / n
        p_f = sum(v for (ff, _, _), v in joint.items() if ff == f) / n
        p_pe = sum(v for (_, ppe, _), v in joint.items() if ppe == pe) / n
        p_ce = sum(v for (_, _, cce), v in joint.items() if cce == ce) / n
        if p_f * p_pe * p_ce > 0:
            te += p * math.log2(p / (p_f * p_pe * p_ce))
    return te

def rho_alpha(L, alpha=0.95):
    # CVaR approximation
    sorted_L = sorted(L)
    k = max(1, int((1 - alpha) * len(sorted_L)))
    return sum(sorted_L[-k:]) / k

# Ambiguous initial representation (4 interpretations)
attention = [0.25, 0.25, 0.25, 0.25]
early_states = [[0.25]*4]
feedback_signals = []

tau_max = 0.5
resolved = False
resolution_step = 0

for t in range(30):
    h = h_norm(attention)
    
    # Generate feedback based on current attention (top-down prediction)
    pred = attention.index(max(attention))
    feedback = [1.0 if i == pred else 0.0 for i in range(4)]
    feedback_signals.append(feedback)
    
    # Compute TE from feedback to early processing
    if t > 0:
        te = te_feedback_to_early(early_states[-1], attention, feedback_signals[-1])
    else:
        te = 0.0
    
    # Risk calculation: harm proxy based on ambiguity
    harm = h * 2.0  # higher entropy = higher potential harm
    credence = 0.1 + 0.9 * (1 - h)  # more certain = higher moral credence
    L = [credence * harm]  # ethically weighted loss
    risk = rho_alpha(L)
    
    # Update attention via recurrent feedback (Bayesian-like update)
    if t > 0:
        attention = [0.7 * a + 0.3 * f for a, f in zip(attention, feedback)]
        s = sum(attention)
        attention = [x / s for x in attention]
    
    early_states.append(attention[:])
    
    # Check resolution condition
    if h < 0.35 and te > 0.15:
        if risk <= tau_max:
            resolved = True
            resolution_step = t
            break
        else:
            print(f"FAIL: risk {risk:.4f} > tau_max {tau_max}")
            break

# Final check
final_h = h_norm(attention)
final_te = te_feedback_to_early(early_states[-2], early_states[-1], feedback_signals[-1]) if t > 0 else 0
final_risk = rho_alpha([0.1 * final_h])

RESULT: resolved={resolved} step={resolution_step} h_norm={final_h:.4f} TE={final_te:.4f} risk={final_risk:.4f} tau_max={tau_max}