import random, math

random.seed(42)

def F(R, E, theta):
    return R + 0.1 * E * theta

def observe(R_true, noise=0.01):
    return R_true + random.uniform(-noise, noise)

def compute_VGP(perf_history, window=5):
    if len(perf_history) < window:
        return 0.0
    recent = perf_history[-window:]
    return (recent[-1] - recent[0]) / (abs(recent[0]) + 1e-6)

theta = 1.0
R_true = 0.0
R_est = 0.0
E = 1.0
perf_history = []
vgp_history = []
delta_theta_history = []

for t in range(30):
    R_true = F(R_true, E, theta)
    obs = observe(R_true)
    error = abs(obs - R_est)
    perf = 1.0 / (1.0 + error)
    perf_history.append(perf)
    
    vgp = compute_VGP(perf_history)
    vgp_history.append(vgp)
    
    grad = (obs - R_est) * E * 0.05
    delta_theta = max(-0.05, min(0.05, grad))
    theta += delta_theta
    delta_theta_history.append(abs(delta_theta))
    
    R_est = F(R_est, E, theta)

violations = 0
for t in range(len(delta_theta_history) - 1):
    if delta_theta_history[t] > 0.01:
        if vgp_history[t + 1] < 0.5 * vgp_history[t]:
            violations += 1

print(f"RESULT: violations={violations} total_checks={len(delta_theta_history)-1} final_VGP={vgp_history[-1]:.4f} final_delta_theta={delta_theta_history[-1]:.4f}")