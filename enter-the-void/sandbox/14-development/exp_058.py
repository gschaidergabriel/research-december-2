import random, math

random.seed(42)

# Body model: R = [pos, vel], u = force, theta = [mass, friction]
def F(R, E, u, theta):
    m, fr = theta
    dt = 0.1
    acc = (u + E) / m - fr * R[1]
    v_next = R[1] + acc * dt
    p_next = R[0] + R[1] * dt
    return [p_next, v_next]

# True system with different params (simulates changed capability)
def F_true(R, E, u):
    return F(R, E, u, [1.5, 0.3])  # true mass=1.5, friction=0.3

# Risk: CVaR-like (95% quantile of position error magnitude)
def risk_alpha(errors, alpha=0.95):
    if not errors: return float('inf')
    sorted_e = sorted(errors)
    idx = max(0, int(alpha * len(sorted_e)) - 1)
    return sum(sorted_e[idx:]) / max(1, len(sorted_e) - idx)

# Transfer entropy approximation: TE(u->R) via lagged correlation
def te_u_to_R(u_hist, r_hist, lag=1):
    if len(u_hist) < lag + 10: return 0.0
    u_lag = u_hist[-(lag+10):-lag]
    r_now = r_hist[-10:]
    mu_u = sum(u_lag)/len(u_lag)
    mu_r = sum(r_now)/len(r_now)
    num = sum((u_lag[i]-mu_u)*(r_now[i]-mu_r) for i in range(10))
    den_u = math.sqrt(sum((x-mu_u)**2 for x in u_lag))
    den_r = math.sqrt(sum((x-mu_r)**2 for x in r_now))
    return abs(num)/(den_u*den_r) if den_u*den_r > 1e-9 else 0.0

# Initial model params (wrong)
theta = [1.0, 0.1]
theta_prime = None
best_risk = float('inf')

R = [0.0, 0.0]
E = 0.0
u_hist, r_hist, pred_errs = [], [], []

# Phase 1: Body discovery (collect data with initial theta)
for t in range(200):
    u = random.uniform(-1, 1)
    E = random.uniform(-0.1, 0.1)
    R_next = F_true(R, E, u)
    R_pred = F(R, E, u, theta)
    err = math.hypot(R_next[0]-R_pred[0], R_next[1]-R_pred[1])
    pred_errs.append(err)
    u_hist.append(u)
    r_hist.append(R_next[0])
    R = R_next

# Phase 2: Parameter search for theta' (grid search)
for m in [1.2, 1.3, 1.4, 1.5, 1.6]:
    for fr in [0.15, 0.2, 0.25, 0.3, 0.35]:
        cand = [m, fr]
        # Simulate with candidate
        R_test = [0.0, 0.0]
        test_errs = []
        for t in range(100):
            u = random.uniform(-1, 1)
            E = random.uniform(-0.1, 0.1)
            R_true = F_true(R_test, E, u)
            R_pred = F(R_test, E, u, cand)
            test_errs.append(math.hypot(R_true[0]-R_pred[0], R_true[1]-R_pred[1]))
            R_test = R_true
        # Check invariant: max pred error < 0.05
        if max(test_errs) < 0.05:
            r = risk_alpha(test_errs)
            if r < best_risk:
                best_risk = r
                theta_prime = cand

# Phase 3: Verify adapted model
R = [0.0, 0.0]
final_errs, final_te = [], []
for t in range(100):
    u = random.uniform(-1, 1)
    E = random.uniform(-0.1, 0.1)
    R_true = F_true(R, E, u)
    R_pred = F(R, E, u, theta_prime)
    err = math.hypot(R_true[0]-R_pred[0], R_true[1]-R_pred[1])
    final_errs.append(err)
    u_hist.append(u)
    r_hist.append(R_true[0])
    te = te_u_to_R(u_hist, r_hist)
    final_te.append(te)
    R = R_true

# Original risk with initial theta
R = [0.0, 0.0]
orig_errs = []
for t in range(100):
    u = random.uniform(-1, 1)
    E = random.uniform(-0.1, 0.1)
    R_true = F_true(R, E, u)
    R_pred = F(R, E, u, theta)
    orig_errs.append(math.hypot(R_true[0]-R_pred[0], R_true[1]-R_pred[1]))
    R = R_true

rho_orig = risk_alpha(orig_errs)
rho_adapt = risk_alpha(final_errs)
max_err = max(final_errs)
avg_te = sum(final_te)/len(final_te)
attribution = 1 if max_err < 0.05 and avg_te > 0.1 else 0

assert theta_prime is not None, "No valid theta' found"
assert max_err < 0.05, f"Invariant violated: max_err={max_err}"
assert rho_adapt < rho_orig, f"Risk not reduced: {rho_adapt} >= {rho_orig}"

print(f"RESULT: theta={theta} theta_prime={theta_prime} rho_orig={rho_orig:.4f} rho_adapt={rho_adapt:.4f} max_err={max_err:.4f} avg_TE={avg_te:.4f} attribution={attribution}")