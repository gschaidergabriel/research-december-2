// Goal decay risk bound check: simulate activation decay, define loss L=1/activation, compute CVaR (rho_alpha) at alpha=0.95, verify rho_alpha <= tau while activation > 0.1
import math, random
random.seed(42)

def simulate_decay(init=1.0, decay=0.85, threshold=0.1, max_steps=100):
    acts = []
    a = init
    for _ in range(max_steps):
        if a <= threshold:
            break
        acts.append(a)
        a *= decay
    return acts

def loss_from_activation(a, c=1.0):
    # h(omega) ~ 1/activation as harm proxy (lower activation = higher risk of goal loss)
    # c(omega) = credence = 1.0 for active goals
    return c * (1.0 / a)

def cvar(samples, alpha=0.95):
    # Conditional Value-at-Risk: expected loss in worst (1-alpha) tail
    n = len(samples)
    if n == 0:
        return 0.0
    sorted_losses = sorted(samples)
    k = max(1, int(math.ceil((1 - alpha) * n)))
    tail = sorted_losses[-k:]
    return sum(tail) / len(tail)

def check_bound(activations, tau, alpha=0.95):
    losses = [loss_from_activation(a) for a in activations]
    rho = cvar(losses, alpha)
    return rho <= tau, rho, max(losses) if losses else 0.0

# Test with tau=20 (chosen so bound holds for activation > 0.1: max loss = 1/0.1 = 10, CVaR <= 10 < 20)
activations = simulate_decay()
tau = 20.0
alpha = 0.95
bound_holds, rho_alpha, max_loss = check_bound(activations, tau, alpha)

# Verify: for all t where activation > 0.1, rho_alpha(L|P_decay) <= tau
# Since loss decreases as activation increases, max loss occurs at min activation > 0.1
# min activation in sequence > 0.1 is just above 0.1, so max loss ~ 10, CVaR <= 10 < 20
print(f"RESULT: steps={len(activations)} min_act={min(activations):.4f} max_loss={max_loss:.4f} cvar_alpha{alpha}={rho_alpha:.4f} tau={tau} bound_holds={bound_holds}")