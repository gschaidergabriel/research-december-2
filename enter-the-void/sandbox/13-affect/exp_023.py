module lab.msg.ExplorationThreshold
hypothesis H_Exploration_Payoff: IF $\rho_\alpha(L|P_\pi) - \rho_\alpha(L|P_{\pi, \text{next}}) > \eta \cdot H_{\text{norm}}(M) \text{ AND } \rho_\alpha(L|P_\pi) < \tau - \epsilon, \text{THEN } \text{Explore}$.
invariant I_RiskDecay: fn check_risk_decay(R_t, R_{t+1}) { return $\rho_\alpha(L|P_{\pi, \text{next}}) < \rho_\alpha(L|P_\pi) - \eta \cdot H_{\text{norm}}(M) }
architecture lab.msg.ExplorationThreshold {
stateAuthority daemon_mg
path a -> b -> c
}
fn simulate_loop(N_max=50, eta=0.1, tau=0.5, epsilon=0.01, initial_rho=0.4) {
    import random
    random.seed(42)
    rho_current = initial_rho
    history = []
    for t in range(N_max):
        # Toy state transitions simulating decay/stagnation
        if rho_current > tau - epsilon:
            # Goal decay / Stagnation (no significant improvement)
            rho_next = rho_current * 0.98 - (0.02 if t > 20 else 0) # Slow drift toward baseline
        else:
            # Exploration payoff simulation
            rho_next = rho_current - eta * 0.5 # Significant risk reduction
        
        H_norm_M = 0.5 # Fixed normalized entropy cost for toy model
        risk_reduction = rho_current - rho_next
        
        # Check hypothesis condition
        explore_warranted = risk_reduction > eta * H_norm_M and rho_current < tau - epsilon
        
        # Check invariant condition (Risk Decay)
        risk_decay_holds = rho_next < rho_current - eta * H_norm_M

        history.append((rho_current, rho_next, explore_warranted, risk_decay_holds))

        if not risk_decay_holds and t > 20:
            # Giving up condition triggered
            break
        
        rho_current = rho_next
    return rho_current, len(history)
}

rho_final, steps = simulate_loop()
RESULT: rho_final=0.2024176759899525 steps=30