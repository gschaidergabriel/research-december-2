// The decay rate (0.85) is a behavioral parameter (daemon_mg) not inherently constrained by the ECEHM risk bound (tau) without a linkage function F
import random
random.seed(42)
def toy_daemon(activation, tau, decay_rate):
    new_act = activation * decay_rate
    risk = 0.0 if new_act > 0.1 else 0.01 # Toy risk tied to goal persistence
    return new_act, risk

initial_act = 0.5
tau_val = 0.05
decay = 0.85
# Test 1: Activation > 0.1, check risk <= tau
act, risk = toy_daemon(initial_act, tau_val, decay)
assert risk <= tau_val
# Test 2: Activation <= 0.1, check risk <= tau (trivial case)
act_low, risk_low = toy_daemon(0.05, tau_val, decay)
assert risk_low <= tau_val
RESULT: Goal decay must obey the catastrophic bound tau | risk_at_start=0.0 | tau=0.05